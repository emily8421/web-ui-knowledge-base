<#
Sync notice: 本文件由 ai-project-template 模板同步维护，派生项目同步时会被覆盖；不应直接修改，通用改进请经 _governance/_proposals/ 回流模板仓库。
check-github-context.ps1 - Inspect Git / GitHub CLI context before push, PR, or merge.

Usage:
  powershell -NoProfile -File scripts/check-github-context.ps1
  powershell -NoProfile -File scripts/check-github-context.ps1 -ExpectedOwner <owner> -ExpectedRepo <repo>
  powershell -NoProfile -File scripts/check-github-context.ps1 -RequireClean   # upgrade dirty-worktree advisories to blocking

Exit semantics (v1.86.9):
  exit 0 = no warnings, or advisories only (WARN printed, human review still required)
  exit 2 = at least one blocker (identity mismatch, gh missing / auth failed / repo view failed,
           or working-tree state under -RequireClean)
  exit 1 = environment error (git missing, not inside a work tree)

Notes:
  This script is read-only. It does not switch accounts, modify remotes,
  push, create PRs, or merge, and it does not run `git fetch` — the optional
  untracked-vs-pull-target intersection check uses the local origin ref only
  and is labeled accordingly (not-checked when the local ref is stale or absent).
  It is intended as a preflight check for multi-repository / multi-AI sessions.
#>
[CmdletBinding()]
param(
  [string]$ExpectedOwner,
  [string]$ExpectedRepo,
  [switch]$RequireClean
)

$ErrorActionPreference = "Stop"

function Test-CommandExists {
  param([string]$Name)
  return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}

function Invoke-TextCommand {
  param(
    [string]$Command,
    [string[]]$Arguments
  )

  try {
    $output = & $Command @Arguments 2>&1
    return [pscustomobject]@{
      ExitCode = $LASTEXITCODE
      Text     = (($output | ForEach-Object { $_.ToString() }) -join "`n").Trim()
    }
  } catch {
    return [pscustomobject]@{
      ExitCode = 1
      Text     = $_.Exception.Message
    }
  }
}

function Write-Item {
  param(
    [string]$Name,
    [string]$Value
  )

  if ([string]::IsNullOrWhiteSpace($Value)) {
    $Value = "(not detected)"
  }
  Write-Host ("{0,-24} {1}" -f ($Name + ":"), $Value)
}

function Get-OriginRepoSlug {
  param([string]$RemoteUrl)

  if ([string]::IsNullOrWhiteSpace($RemoteUrl)) {
    return $null
  }

  if ($RemoteUrl -match 'github\.com[:/](?<owner>[^/]+)/(?<repo>.+)$') {
    $repoName = $Matches.repo -replace '\.git$', ''
    return [pscustomobject]@{
      Owner = $Matches.owner
      Repo  = $repoName
      Slug  = "$($Matches.owner)/$repoName"
    }
  }

  return $null
}

Write-Host "==> Git / GitHub context preflight (read-only)"

if (-not (Test-CommandExists "git")) {
  Write-Error "git is not installed or not on PATH."
  exit 1
}

$insideWorkTree = (Invoke-TextCommand "git" @("rev-parse", "--is-inside-work-tree"))
if ($insideWorkTree.ExitCode -ne 0 -or $insideWorkTree.Text -ne "true") {
  Write-Error "Current directory is not inside a Git work tree."
  exit 1
}

$repoRoot = (Invoke-TextCommand "git" @("rev-parse", "--show-toplevel")).Text
$branch = (Invoke-TextCommand "git" @("branch", "--show-current")).Text
$status = (Invoke-TextCommand "git" @("status", "--short", "--branch", "--untracked-files=all")).Text
$remoteUrl = (Invoke-TextCommand "git" @("remote", "get-url", "origin")).Text
$remoteSlug = Get-OriginRepoSlug -RemoteUrl $remoteUrl
$userName = (Invoke-TextCommand "git" @("config", "user.name")).Text
$userEmail = (Invoke-TextCommand "git" @("config", "user.email")).Text

Write-Item "repo root" $repoRoot
Write-Item "branch" $branch
Write-Item "origin" $remoteUrl
Write-Item "origin slug" $(if ($remoteSlug) { $remoteSlug.Slug } else { "(not a github.com remote or not detected)" })
Write-Item "git user.name" $userName
Write-Item "git user.email" $userEmail
Write-Host ""
Write-Host "==> Git status"
Write-Host $status

$blockers = New-Object System.Collections.Generic.List[string]
$advisories = New-Object System.Collections.Generic.List[string]

if ($ExpectedOwner -and $remoteSlug -and ($remoteSlug.Owner -ne $ExpectedOwner)) {
  $blockers.Add("Expected owner '$ExpectedOwner' but origin owner is '$($remoteSlug.Owner)'.")
}

if ($ExpectedRepo -and $remoteSlug -and ($remoteSlug.Repo -ne $ExpectedRepo)) {
  $blockers.Add("Expected repo '$ExpectedRepo' but origin repo is '$($remoteSlug.Repo)'.")
}

if (-not [string]::IsNullOrWhiteSpace($status) -and ($status -match '(?m)^\?\?|^ [MDARC]|^[MDARC] ')) {
  # Classify working-tree state (v1.86.9): tracked changes vs untracked paths
  # vs untracked paths belonging to registered isolated worktrees.
  $trackedChanges = New-Object System.Collections.Generic.List[string]
  $untrackedPaths = New-Object System.Collections.Generic.List[string]
  foreach ($line in ($status -split "`n")) {
    if ($line -match '^##') { continue }
    if ($line -match '^\?\?\s*"?([^"]+?)"?\s*$') {
      $untrackedPaths.Add(($Matches[1] -replace '\\', '/'))
      continue
    }
    if ($line -match '^([MARDUC ][MARDUC]|[MARDUC][MARDUC ])\s') {
      $trackedChanges.Add($line.Trim())
    }
  }

  $repoRootNorm = ($repoRoot -replace '\\', '/').TrimEnd('/')
  $registeredWorktrees = New-Object System.Collections.Generic.List[string]
  $wtList = Invoke-TextCommand "git" @("worktree", "list", "--porcelain")
  foreach ($wtLine in ($wtList.Text -split "`n")) {
    if ($wtLine -match '^worktree (.+)$') {
      $wtPath = (($Matches[1] -replace '\\', '/')).TrimEnd('/')
      # git worktree list returns absolute paths; status shows repo-relative paths.
      # Normalize in-repo worktree paths to repo-relative before prefix matching.
      if ($wtPath -eq $repoRootNorm) { continue }
      if ($wtPath -like ($repoRootNorm + '/*')) {
        $wtPath = $wtPath.Substring($repoRootNorm.Length + 1)
      } else {
        continue
      }
      $registeredWorktrees.Add($wtPath)
    }
  }

  $worktreeUntracked = New-Object System.Collections.Generic.List[string]
  $generalUntracked = New-Object System.Collections.Generic.List[string]
  foreach ($p in $untrackedPaths) {
    $pNorm = $p.TrimEnd('/')
    $isWorktreeDir = $false
    foreach ($wtPath in $registeredWorktrees) {
      if (($pNorm -eq $wtPath) -or ($pNorm -like ($wtPath + '/*'))) {
        $isWorktreeDir = $true
        break
      }
    }
    if ($isWorktreeDir) { $worktreeUntracked.Add($p) } else { $generalUntracked.Add($p) }
  }

  function Add-WorktreeAdvisory {
    param([string]$Text)
    if ($RequireClean) { $blockers.Add($Text) } else { $advisories.Add($Text) }
  }

  if ($trackedChanges.Count -gt 0) {
    Add-WorktreeAdvisory ("Working tree has tracked uncommitted changes (" + $trackedChanges.Count + " path(s)). Do not push / merge until you confirm these changes are intended.")
  }
  if ($generalUntracked.Count -gt 0) {
    $shown = ($generalUntracked | Select-Object -First 8) -join ", "
    $suffix = ""
    if ($generalUntracked.Count -gt 8) { $suffix = (" (+ " + ($generalUntracked.Count - 8) + " more)") }
    Add-WorktreeAdvisory ("Untracked paths not covered by .gitignore (" + $generalUntracked.Count + "): " + $shown + $suffix + ". Verify ownership and overwrite risk (e.g. against pull targets) before remote operations.")
  }
  if ($worktreeUntracked.Count -gt 0) {
    $wtDirs = ($worktreeUntracked | ForEach-Object { $_.TrimEnd('/') }) | Select-Object -Unique
    Add-WorktreeAdvisory ("Untracked paths belong to registered isolated worktrees (" + (($wtDirs | Select-Object -First 5) -join ", ") + "). Expected while those worktrees are in use; remove them via 'git worktree remove' after their branches are merged and cleaned.")
  }

  # Best-effort intersection check against the local origin default branch.
  # No fetch is performed here (this script stays network-free for git);
  # a stale local ref is labeled as such instead of being presented as fresh.
  $defaultRef = (Invoke-TextCommand "git" @("rev-parse", "--abbrev-ref", "--symbolic-full-name", "origin/HEAD")).Text
  if ($defaultRef -notmatch '^origin/') { $defaultRef = "origin/main" }
  $targetSha = Invoke-TextCommand "git" @("rev-parse", "--verify", "--quiet", $defaultRef)
  if ($targetSha.ExitCode -ne 0) {
    Write-Host ("Intersection check: not-checked (no local ref " + $defaultRef + "; run git fetch for a fresh pull target).")
  } else {
    $headSha = (Invoke-TextCommand "git" @("rev-parse", "HEAD")).Text
    if ($headSha -eq $targetSha.Text) {
      Write-Host ("Intersection check: not-checked (local " + $defaultRef + " == HEAD; run git fetch for a fresh pull target).")
    } else {
      $diffPaths = (Invoke-TextCommand "git" @("diff", "--name-only", "HEAD", $defaultRef)).Text -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }
      $intersect = @($untrackedPaths | Where-Object { $p = $_.TrimEnd('/'); $diffPaths -contains $p -or ($diffPaths | Where-Object { $_ -like ($p + '/*') }) })
      if ($intersect.Count -gt 0) {
        Write-Host ("Intersection check: ATTENTION — untracked paths would be touched by a pull to " + $defaultRef + ": " + ($intersect | Select-Object -First 8 -join ", ") + " (based on local ref, no fetch; run git fetch for a fresh state).")
      } else {
        Write-Host ("Intersection check: no overlap between untracked paths and local " + $defaultRef + " diff (based on local ref, no fetch; run git fetch for a fresh state).")
      }
    }
  }
}

Write-Host ""
Write-Host "==> GitHub CLI"
if (-not (Test-CommandExists "gh")) {
  $blockers.Add("gh is not installed or not on PATH. PR / merge commands will fail until gh is installed and authenticated.")
  Write-Host "gh: (not installed)"
} else {
  Write-Host "Running: gh auth status"
  $auth = Invoke-TextCommand "gh" @("auth", "status")
  Write-Host $auth.Text
  if ($auth.ExitCode -ne 0) {
    $blockers.Add("gh auth status failed. Run gh auth login or refresh GitHub CLI credentials before remote operations.")
  }

  $repoView = Invoke-TextCommand "gh" @("repo", "view", "--json", "nameWithOwner,url,viewerPermission")
  if ($repoView.ExitCode -eq 0 -and -not [string]::IsNullOrWhiteSpace($repoView.Text)) {
    try {
      $repoInfo = $repoView.Text | ConvertFrom-Json
      Write-Host ""
      Write-Host "==> gh repo view"
      Write-Item "repo" $repoInfo.nameWithOwner
      Write-Item "url" $repoInfo.url
      Write-Item "viewer permission" $repoInfo.viewerPermission
    } catch {
      $blockers.Add("Could not parse gh repo view JSON output.")
    }
  } else {
    $blockers.Add("gh repo view failed. Active gh account may lack access to this repository, or authentication may be missing / expired.")
    if ($repoView.Text) {
      Write-Host ""
      Write-Host "gh repo view output:"
      Write-Host $repoView.Text
    }
  }
}

Write-Host ""
if ($blockers.Count -gt 0) {
  Write-Host ("==> Blocking (" + $blockers.Count + ")")
  foreach ($blocker in $blockers) {
    Write-Host ("BLOCK  " + $blocker)
  }
  if ($advisories.Count -gt 0) {
    Write-Host ("==> Advisory (" + $advisories.Count + ")")
    foreach ($advisory in $advisories) {
      Write-Host ("WARN   " + $advisory)
    }
  }
  Write-Host ""
  Write-Host "Preflight finished with blocking issues. Resolve blockers and re-run before push / PR / merge."
  exit 2
}

if ($advisories.Count -gt 0) {
  Write-Host ("==> Advisory (" + $advisories.Count + ")")
  foreach ($advisory in $advisories) {
    Write-Host ("WARN   " + $advisory)
  }
  Write-Host ""
  Write-Host "Preflight finished with advisories only (exit 0). Review each advisory and make the call; still confirm the target operation before push / PR / merge."
  exit 0
}

Write-Host "OK preflight finished without warnings. Still confirm the target operation before push / PR / merge."
exit 0

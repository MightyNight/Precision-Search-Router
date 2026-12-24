param(
    [ValidateSet("auto", "antigravity", "claude", "cursor", "codex", "dsh", "agents")]
    [string]$Target = "auto",
    [string]$TargetDir = "",
    [switch]$WithRule,
    [switch]$NoRule
)

$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillName = "precision-search-router"

function Resolve-SkillRoot([string]$t) {
    switch ($t) {
        "antigravity" { return (Join-Path $HOME ".gemini\config\skills") }
        "claude"      { return (Join-Path $HOME ".claude\skills") }
        "cursor"      { return (Join-Path $HOME ".cursor\skills") }
        "codex"       { return (Join-Path $HOME ".codex\skills") }
        "dsh"         { return (Join-Path $HOME ".dsh\skills") }
        "agents"      { return (Join-Path $HOME ".agents\skills") }
        default {
            $candidates = @(
                (Join-Path $HOME ".gemini\config\skills"),
                (Join-Path $HOME ".claude\skills"),
                (Join-Path $HOME ".cursor\skills"),
                (Join-Path $HOME ".codex\skills"),
                (Join-Path $HOME ".dsh\skills"),
                (Join-Path $HOME ".agents\skills")
            )
            foreach ($c in $candidates) {
                if (Test-Path $c) { return $c }
            }
            return (Join-Path $HOME ".gemini\config\skills")
        }
    }
}

$SkillRoot = Resolve-SkillRoot $Target
if (-not $TargetDir) {
    $TargetDir = Join-Path $SkillRoot $SkillName
}

$Src = Join-Path $RepoDir "skills\$SkillName"
New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
Copy-Item -Path (Join-Path $Src "*") -Destination $TargetDir -Recurse -Force
Write-Host "[OK] Skill 已安装至: $TargetDir"

$IsAntigravity = ($Target -eq "antigravity") -or ($SkillRoot -like "*\.gemini\config\skills*")
if (-not $NoRule -and ($WithRule -or $IsAntigravity)) {
    $RuleDir = Join-Path $HOME ".gemini\config\rules"
    New-Item -ItemType Directory -Force -Path $RuleDir | Out-Null
    Copy-Item -Path (Join-Path $RepoDir "rules\default-web-search.md") -Destination (Join-Path $RuleDir "default-web-search.md") -Force
    Write-Host "[OK] Antigravity 全局触发规则已安装至: $RuleDir\default-web-search.md"
}

Write-Host ""
Write-Host "下一步（零泄密交互配置，未配置平台自动跳过）："
Write-Host "  1) 仅配置 4 个免费主力并自动打开官网: python `"$RepoDir\scripts\setup_keys.py`" --only-free --open"
Write-Host "  2) 查看激活状态与余额               : python `"$RepoDir\scripts\setup_keys.py`" --status"
Write-Host "  3) 小白逐步操作 SOP                 : $RepoDir\docs\SETUP_SOP.md"
<#
.SYNOPSIS
  Builds a clean client-preview zip package containing only public site files.
.DESCRIPTION
  Packages HTML, CSS, JS, images, icons, manifest, robots, and sitemap into
  dist/akechi-site-preview.zip while excluding all internal artifacts, git history,
  review pack, and planning documentation.
#>

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$distDir = Join-Path $repoRoot "dist"
$zipPath = Join-Path $distDir "akechi-site-preview.zip"
$stageDir = Join-Path $distDir "_stage"

Write-Host "Creating distribution directory..."
if (Test-Path $distDir) {
    Remove-Item $distDir -Recurse -Force
}
New-Item -ItemType Directory -Path $stageDir -Force | Out-Null

Write-Host "Copying public website files..."

# Root web files
$rootFiles = @("index.html", "404.html", "apple-touch-icon.png", "robots.txt", "sitemap.xml", "site.webmanifest")
foreach ($f in $rootFiles) {
    $src = Join-Path $repoRoot $f
    if (Test-Path $src) {
        Copy-Item $src -Destination $stageDir
    }
}

# Subdirectories: ja, en, assets
Copy-Item (Join-Path $repoRoot "ja") -Destination $stageDir -Recurse
Copy-Item (Join-Path $repoRoot "en") -Destination $stageDir -Recurse
Copy-Item (Join-Path $repoRoot "assets") -Destination $stageDir -Recurse

# Clean temporary files from staging if any
Get-ChildItem -Path $stageDir -Filter "*_temp*" -Recurse | Remove-Item -Force

Write-Host "Compressing to $zipPath..."
Compress-Archive -Path "$stageDir\*" -DestinationPath $zipPath -CompressionLevel Optimal

# Remove temporary staging directory
Remove-Item $stageDir -Recurse -Force

$size = (Get-Item $zipPath).Length
Write-Host "Preview package created successfully: dist/akechi-site-preview.zip ($([math]::Round($size / 1KB, 2)) KB)"

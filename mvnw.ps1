# PowerShell Maven Wrapper (Auto-downloads Maven if missing)
$mavenVersion = "3.9.6"
$mavenDir = Join-Path $PSScriptRoot ".maven"
$mavenHome = Join-Path $mavenDir "apache-maven-$mavenVersion"
$mvnCmd = Join-Path $mavenHome "bin\mvn.cmd"

if (-not (Test-Path $mvnCmd)) {
    Write-Host "Maven wrapper: Maven not found in project. Downloading Apache Maven $mavenVersion..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Force -Path $mavenDir | Out-Null
    
    $zipPath = Join-Path $mavenDir "maven.zip"
    $url = "https://archive.apache.org/dist/maven/maven-3/$mavenVersion/binaries/apache-maven-$mavenVersion-bin.zip"
    
    try {
        Write-Host "Downloading from $url..." -ForegroundColor Cyan
        Invoke-WebRequest -Uri $url -OutFile $zipPath -UseBasicParsing
        
        Write-Host "Extracting archive..." -ForegroundColor Cyan
        Expand-Archive -Path $zipPath -DestinationPath $mavenDir -Force
        
        Remove-Item $zipPath -Force
        Write-Host "Maven $mavenVersion successfully installed locally!" -ForegroundColor Green
    }
    catch {
        Write-Error "Failed to download or extract Maven: $_"
        exit 1
    }
}

# Run the command with arguments passed to the script
& $mvnCmd $args

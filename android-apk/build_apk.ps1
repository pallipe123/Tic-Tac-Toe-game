$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Sdk = Join-Path $env:LOCALAPPDATA "Android\Sdk"
$BuildTools = Join-Path $Sdk "build-tools\36.0.0"
$AndroidJar = Join-Path $Sdk "platforms\android-36\android.jar"
$JbrBin = "C:\Program Files\Android\Android Studio\jbr\bin"
$JavacExe = Join-Path $JbrBin "javac.exe"
$KeytoolExe = Join-Path $JbrBin "keytool.exe"

$Manifest = Join-Path $Root "AndroidManifest.xml"
$SrcRoot = Join-Path $Root "src"
$Assets = Join-Path $Root "assets"
$BuildDir = Join-Path $Root "build"
$DistDir = Join-Path $Root "dist"

$UnsignedApk = Join-Path $BuildDir "tictactoe-unsigned.apk"
$AlignedApk = Join-Path $BuildDir "tictactoe-aligned.apk"
$DexFile = Join-Path $BuildDir "classes.dex"
$FinalApk = Join-Path $DistDir "tictactoe-pro-debug.apk"

$JavaOut = Join-Path $BuildDir "obj"

if (!(Test-Path $AndroidJar)) { throw "android.jar not found: $AndroidJar" }
if (!(Test-Path $BuildTools)) { throw "Build-tools not found: $BuildTools" }
if (!(Test-Path $JavacExe)) { throw "javac not found: $JavacExe" }
if (!(Test-Path $KeytoolExe)) { throw "keytool not found: $KeytoolExe" }

$env:JAVA_HOME = (Split-Path -Parent $JbrBin)
$env:Path = "$JbrBin;$env:Path"

New-Item -ItemType Directory -Force -Path $JavaOut | Out-Null
New-Item -ItemType Directory -Force -Path $DistDir | Out-Null

Copy-Item -Force (Join-Path (Split-Path -Parent $Root) "app.html") (Join-Path $Assets "app.html")
Copy-Item -Force (Join-Path (Split-Path -Parent $Root) "manifest.json") (Join-Path $Assets "manifest.json") -ErrorAction SilentlyContinue
Copy-Item -Force (Join-Path (Split-Path -Parent $Root) "sw.js") (Join-Path $Assets "sw.js") -ErrorAction SilentlyContinue

$MainJava = Join-Path $SrcRoot "com\tictactoe\app\MainActivity.java"

& $JavacExe -source 1.8 -target 1.8 -bootclasspath $AndroidJar -d $JavaOut $MainJava

& (Join-Path $BuildTools "d8.bat") --output $BuildDir (Join-Path $JavaOut "com\tictactoe\app\MainActivity.class")

if (Test-Path $UnsignedApk) { Remove-Item -Force $UnsignedApk }
& (Join-Path $BuildTools "aapt.exe") package -f -M $Manifest -I $AndroidJar -A $Assets -F $UnsignedApk

Push-Location $BuildDir
& (Join-Path $BuildTools "aapt.exe") add $UnsignedApk "classes.dex"
Pop-Location

if (Test-Path $AlignedApk) { Remove-Item -Force $AlignedApk }
& (Join-Path $BuildTools "zipalign.exe") -f 4 $UnsignedApk $AlignedApk

$DebugKeystore = Join-Path $env:USERPROFILE ".android\debug.keystore"
if (!(Test-Path $DebugKeystore)) {
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $DebugKeystore) | Out-Null
    & $KeytoolExe -genkeypair -v -keystore $DebugKeystore -storepass android -alias androiddebugkey -keypass android -dname "CN=Android Debug,O=Android,C=US" -keyalg RSA -keysize 2048 -validity 10000
}

if (Test-Path $FinalApk) { Remove-Item -Force $FinalApk }
& (Join-Path $BuildTools "apksigner.bat") sign --ks $DebugKeystore --ks-pass pass:android --key-pass pass:android --out $FinalApk $AlignedApk

& (Join-Path $BuildTools "apksigner.bat") verify $FinalApk

Write-Host "APK created:" $FinalApk

& adb install -r $FinalApk
Write-Host "Installed on connected device."

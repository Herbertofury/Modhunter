@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "errorlevel="
set "release=%~dp0..\native\target\release"
set "source=false"
set "desktop=false"
set "cli=false"
if not "%~2"=="" goto usage
if /i "%~1"=="--help" goto help
if not "%~1"=="" if /i not "%~1"=="--check" goto usage

if exist "%~dp0..\native\Cargo.toml" if not exist "%~dp0..\native\Cargo.toml\" set "source=true"
for %%F in ("%release%\Modhunter.exe" "%release%\modhunter-cli.exe") do (
  if exist "%%~fF" if not exist "%%~fF\" if not "%%~zF"=="0" (
    if /i "%%~nxF"=="Modhunter.exe" set "desktop=true"
    if /i "%%~nxF"=="modhunter-cli.exe" set "cli=true"
  )
)
if /i "%~1"=="--check" goto check
if "%source%"=="false" goto missing
if "%desktop%"=="false" goto missing

pushd "%release%" || goto missing
"%release%\Modhunter.exe"
set "result=%errorlevel%"
popd
if not "%result%"=="0" echo Modhunter exited with code %result%. Verify the native build and WebView2 runtime. 1>&2
exit /b %result%

:check
echo {"mode":"presence-only","source":%source%,"desktop":%desktop%,"cli":%cli%,"launched":false}
if "%source%"=="false" exit /b 1
if "%desktop%"=="false" exit /b 1
if "%cli%"=="false" exit /b 1
exit /b 0

:missing
echo Modhunter's native Windows build is unavailable. No installation was attempted.
echo Extract Modhunter-Rust-Windows.zip and open Modhunter.exe from the extracted folder:
echo https://github.com/Herbertofury/Modhunter/releases/latest
echo Building from source? See native\README.md for native\target\release\Modhunter.exe.
pause
exit /b 1

:help
echo Run_ModHunter.bat opens the local native Windows release build.
echo Run_ModHunter.bat --check reports source, desktop and CLI file presence as JSON.
exit /b 0

:usage
echo Usage: Run_ModHunter.bat [--check ^| --help] 1>&2
exit /b 2

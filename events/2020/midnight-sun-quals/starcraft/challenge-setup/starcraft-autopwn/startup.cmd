PowerShell -Command "Set-ExecutionPolicy Unrestricted" >> "%TEMP%\StartupLog.txt" 2>&1
PowerShell C:\Users\Administrator\Downloads\victim.ps1 >> "%TEMP%\StartupLog.txt" 2>&1

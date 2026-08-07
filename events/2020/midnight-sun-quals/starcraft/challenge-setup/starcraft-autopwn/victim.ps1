while($true)
{
    #Set-DisplayResolution -Width 640 -Height 480 # Doesn't work
    Copy-Item "C:\Program Files (x86)\Python38-32\README.txt" -Destination "C:\Users\Administrator\Desktop\flag.txt"
    Set-Location -Path "C:\Users\Administrator\Downloads\bot"
    & "C:\Program Files (x86)\Python38-32\python.exe" "C:\Users\Administrator\Downloads\bot\run-sc.py"
    Start-Sleep -Seconds 10
}

#Restart-Computer -Force # Old version idea, will not work

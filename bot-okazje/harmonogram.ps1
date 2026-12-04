param([string]$Godzina = "07:30")
$ErrorActionPreference = "Stop"
try {
    $folder = $PSScriptRoot
    $bat = Join-Path $folder "uruchom_w_tle.bat"
    $akcja = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c `"$bat`"" -WorkingDirectory $folder
    $kiedy = New-ScheduledTaskTrigger -Daily -At $Godzina
    # StartWhenAvailable: jesli komputer byl wylaczony o tej godzinie, zadanie ruszy po wlaczeniu
    $opcje = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30)
    Register-ScheduledTask -TaskName "BotOkazje" -Action $akcja -Trigger $kiedy -Settings $opcje -Force | Out-Null
    Write-Host ""
    Write-Host "[OK] Gotowe. Bot uruchomi sie codziennie o $Godzina."
    Write-Host "     Jesli komputer bedzie wtedy wylaczony, bot ruszy po wlaczeniu."
    Write-Host "     Zeby to wylaczyc, uruchom plik wylacz_codziennie.bat"
    exit 0
} catch {
    Write-Host ""
    Write-Host "[BLAD] $($_.Exception.Message)"
    exit 1
}

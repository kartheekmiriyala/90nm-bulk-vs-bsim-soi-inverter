@echo off
cd /d "%~dp0"
echo ========================================================
echo   Launching ngspice GUI Waveforms for Kartheek (EC23I2006)
echo ========================================================
echo [1/2] Opening DC Voltage Transfer Characteristics (VTC)...
start "" ".\Spice64\bin\ngspice.exe" "run_gui_vtc.sp"
timeout /t 2 /nobreak >nul
echo [2/2] Opening Transient 500MHz Propagation Delay...
start "" ".\Spice64\bin\ngspice.exe" "run_gui_transient.sp"
echo Done! Interactive ngspice GUI windows are now open on your desktop.

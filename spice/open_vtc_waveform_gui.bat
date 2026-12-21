@echo off
cd /d "%~dp0"
echo Launching ngspice GUI for DC VTC Waveforms (Kartheek EC23I2006)...
start "" ".\Spice64\bin\ngspice.exe" "run_gui_vtc.sp"

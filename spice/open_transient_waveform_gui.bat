@echo off
cd /d "%~dp0"
echo Launching ngspice GUI for Transient Waveforms (Kartheek EC23I2006)...
start "" ".\Spice64\bin\ngspice.exe" "run_gui_transient.sp"

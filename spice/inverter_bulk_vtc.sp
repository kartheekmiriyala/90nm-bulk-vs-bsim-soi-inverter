* ============================================================================
* CMOS Inverter VTC Simulation - 90nm Bulk CMOS (GPDK 90nm equivalent)
* ============================================================================

.include "models/bulk_90nm.mod"

* Power Supply & Input Sources
Vdd vdd 0 DC 1.0
Vin in  0 DC 0.0

* Inverter Transistors (Bulk CMOS: 4 terminals: D G S B)
* Sizing: Wn = 180nm, Wp = 360nm (beta = 2.0), L = 90nm
M1 out in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2 out in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u

* Output Load Capacitance
Cload out 0 5fF

* Simulation Options
.options nomod post accurate

* Control Block for Automated VTC Analysis
.control
  run
  dc Vin 0 1.0 0.001

  * Save DC VTC sweep data to text file for Python analysis
  wrdata vtc_bulk.dat v(in) v(out)

  * Measure Output High and Output Low
  meas dc voh FIND v(out) AT=0.0
  meas dc vol FIND v(out) AT=1.0

  * Measure Switching Threshold (VM where Vout = Vin)
  meas dc vm WHEN v(out)=v(in)

  * Calculate derivative d(Vout)/d(Vin)
  let deriv = deriv(v(out))

  * Measure VIL and VIH (slope = -1)
  meas dc vil WHEN deriv=-1.0 CROSS=1
  meas dc vih WHEN deriv=-1.0 CROSS=2

  * Compute Noise Margins
  let nml = vil - vol
  let nmh = voh - vih
  print voh vol vm vil vih nml nmh
.endc

.end

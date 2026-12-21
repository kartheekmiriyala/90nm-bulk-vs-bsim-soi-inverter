* ============================================================================
* CMOS Inverter Transient Simulation - 90nm Bulk CMOS (GPDK 90nm equivalent)
* ============================================================================

.include "models/bulk_90nm.mod"

* Power Supply
Vdd vdd 0 DC 1.0

* Input Signal: Period = 2ns (500MHz), Tr = Tf = 20ps, Ton = 0.98ns
Vin in 0 PULSE(0.0 1.0 0.1n 20p 20p 0.98n 2.0n)

* Inverter Transistors (Bulk CMOS: 4 terminals: D G S B)
* Sizing: Wn = 180nm, Wp = 360nm (beta = 2.0), L = 90nm
M1 out in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2 out in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u

* Load Capacitance
Cload out 0 5fF

* Simulation Options
.options nomod post accurate

* Control Block for Automated Transient & Power Analysis
.control
  run
  tran 0.5p 4.5n

  * Save time-domain waveform data
  wrdata tran_bulk.dat v(in) v(out) i(Vdd)

  * Measure Rise Time (10% to 90% of VDD = 0.1V to 0.9V)
  meas tran tr TRIG v(out) VAL=0.10 RISE=1 TARG v(out) VAL=0.90 RISE=1

  * Measure Fall Time (90% to 10% of VDD = 0.9V to 0.1V)
  meas tran tf TRIG v(out) VAL=0.90 FALL=1 TARG v(out) VAL=0.10 FALL=1

  * Measure Propagation Delay High-to-Low (Input 50% rise -> Output 50% fall)
  meas tran tphl TRIG v(in) VAL=0.50 RISE=1 TARG v(out) VAL=0.50 FALL=1

  * Measure Propagation Delay Low-to-High (Input 50% fall -> Output 50% rise)
  meas tran tplh TRIG v(in) VAL=0.50 FALL=1 TARG v(out) VAL=0.50 RISE=1

  * Compute Average Propagation Delay
  let tp = (tphl + tplh) / 2.0

  * Measure Average Supply Current across one full switching cycle (2.0ns to 4.0ns)
  meas tran iavg AVG i(Vdd) FROM=2.0n TO=4.0n

  * Compute Average Power Dissipation (Pavg = VDD * |iavg|)
  let pavg = 1.0 * abs(iavg)

  * Compute Power-Delay Product (PDP = Pavg * tp)
  let pdp = pavg * tp

  * Compute Energy-Delay Product (EDP = PDP * tp = Pavg * tp^2)
  let edp = pdp * tp

  print tr tf tphl tplh tp iavg pavg pdp edp
.endc

.end

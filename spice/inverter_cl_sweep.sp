* ============================================================================
* Load Capacitance Sweep Simulation - Bulk vs SOI (CL = 1fF to 20fF)
* ============================================================================

.include "models/gpdk90_bulk.mod"
.include "models/bsim_soi.mod"

* Power Supply
Vdd vdd 0 DC 1.0

* Input Signal: Period = 2ns (500MHz), Tr = Tf = 20ps
Vin in 0 PULSE(0.0 1.0 0.1n 20p 20p 0.98n 2.0n)

* Inverter 1: Bulk 90nm
M1N out_bulk in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M1P out_bulk in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL_bulk out_bulk 0 5fF

* Inverter 2: SOI 90nm
M2N out_soi in 0   0   nmos_soi L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2P out_soi in vdd vdd pmos_soi L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL_soi out_soi 0 5fF

.options nomod post accurate

.control
  run
  tran 0.5p 4.5n
  wrdata cl_comparison_5fF.dat v(in) v(out_bulk) v(out_soi)
.endc

.end

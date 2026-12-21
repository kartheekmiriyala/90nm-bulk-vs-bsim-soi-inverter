* Combined Transient Simulation: Bulk vs SOI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 PULSE(0.0 1.0 0.1n 20p 20p 0.98n 2.0n)

* Bulk Inverter
M1B out_bulk in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2B out_bulk in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL1 out_bulk 0 5fF

* SOI Inverter (Body-Contacted)
MN_BC out_soi_bc in 0   0 0   N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_BC out_soi_bc in vdd 0 vdd P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL2 out_soi_bc 0 5fF

* SOI Inverter (Floating-Body)
MN_FB out_soi_fb in 0   0 N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_FB out_soi_fb in vdd 0 P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL3 out_soi_fb 0 5fF

.options nomod post accurate

.control
  run
  tran 0.5p 4.5n
  wrdata tran_data.dat v(in) v(out_bulk) v(out_soi_bc) v(out_soi_fb)

  * Bulk
  meas tran tr_b TRIG v(out_bulk) VAL=0.10 RISE=1 TARG v(out_bulk) VAL=0.90 RISE=1
  meas tran tf_b TRIG v(out_bulk) VAL=0.90 FALL=1 TARG v(out_bulk) VAL=0.10 FALL=1
  meas tran tphl_b TRIG v(in) VAL=0.50 RISE=1 TARG v(out_bulk) VAL=0.50 FALL=1
  meas tran tplh_b TRIG v(in) VAL=0.50 FALL=1 TARG v(out_bulk) VAL=0.50 RISE=1
  let tp_b = (tphl_b + tplh_b)/2.0
  meas tran iavg_b AVG i(Vdd) FROM=2.0n TO=4.0n

  * SOI BC
  meas tran tr_sbc TRIG v(out_soi_bc) VAL=0.10 RISE=1 TARG v(out_soi_bc) VAL=0.90 RISE=1
  meas tran tf_sbc TRIG v(out_soi_bc) VAL=0.90 FALL=1 TARG v(out_soi_bc) VAL=0.10 FALL=1
  meas tran tphl_sbc TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_bc) VAL=0.50 FALL=1
  meas tran tplh_sbc TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_bc) VAL=0.50 RISE=1
  let tp_sbc = (tphl_sbc + tplh_sbc)/2.0

  * SOI FB
  meas tran tr_sfb TRIG v(out_soi_fb) VAL=0.10 RISE=1 TARG v(out_soi_fb) VAL=0.90 RISE=1
  meas tran tf_sfb TRIG v(out_soi_fb) VAL=0.90 FALL=1 TARG v(out_soi_fb) VAL=0.10 FALL=1
  meas tran tphl_sfb TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_fb) VAL=0.50 FALL=1
  meas tran tplh_sfb TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_fb) VAL=0.50 RISE=1
  let tp_sfb = (tphl_sfb + tplh_sfb)/2.0

  print tr_b tf_b tphl_b tplh_b tp_b
  print tr_sbc tf_sbc tphl_sbc tplh_sbc tp_sbc
  print tr_sfb tf_sfb tphl_sfb tplh_sfb tp_sfb
.endc
.end

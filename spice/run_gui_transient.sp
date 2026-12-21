* Combined Transient Simulation with Auto-Plot for GUI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 PULSE(0.0 1.0 0.1n 20p 20p 0.98n 2.0n)

* Bulk Inverter (Case 1)
M1B out_bulk in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2B out_bulk in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL1 out_bulk 0 5fF

* SOI Inverter Body-Contacted (Case 2 - BC)
MN_BC out_soi_bc in 0   0 0   N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_BC out_soi_bc in vdd 0 vdd P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL2 out_soi_bc 0 5fF

* SOI Inverter Floating-Body (Case 2 - FB)
MN_FB out_soi_fb in 0   0 N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_FB out_soi_fb in vdd 0 P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL3 out_soi_fb 0 5fF

.control
  tran 0.5p 4.5n
  
  echo "=========================================================="
  echo " SIMULATION: TRANSIENT PROPAGATION DELAY (500 MHz)"
  echo " Student: Kartheek Miriyala | Roll Number: EC23I2006"
  echo "=========================================================="
  
  meas tran tphl_bulk TRIG v(in) VAL=0.50 RISE=1 TARG v(out_bulk) VAL=0.50 FALL=1
  meas tran tplh_bulk TRIG v(in) VAL=0.50 FALL=1 TARG v(out_bulk) VAL=0.50 RISE=1
  let tp_bulk = (tphl_bulk + tplh_bulk)/2.0

  meas tran tphl_soi_bc TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_bc) VAL=0.50 FALL=1
  meas tran tplh_soi_bc TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_bc) VAL=0.50 RISE=1
  let tp_soi_bc = (tphl_soi_bc + tplh_soi_bc)/2.0

  meas tran tphl_soi_fb TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_fb) VAL=0.50 FALL=1
  meas tran tplh_soi_fb TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_fb) VAL=0.50 RISE=1
  let tp_soi_fb = (tphl_soi_fb + tplh_soi_fb)/2.0

  echo "----------------------------------------------------------"
  print tp_bulk tp_soi_bc tp_soi_fb
  echo "----------------------------------------------------------"
  
  plot v(in) v(out_bulk) v(out_soi_bc) v(out_soi_fb) title "Transient: Bulk vs. BSIM-SOI (Kartheek EC23I2006)"
.endc
.end

* Combined DC VTC Simulation with Auto-Plot for GUI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 DC 0.0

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
  dc Vin 0 1.0 0.001
  
  echo "=========================================================="
  echo " SIMULATION: DC VOLTAGE TRANSFER CHARACTERISTICS (VTC)"
  echo " Student: Kartheek Miriyala | Roll Number: EC23I2006"
  echo "=========================================================="
  
  meas dc vm_bulk WHEN v(out_bulk)=v(in)
  meas dc vm_soi_bc WHEN v(out_soi_bc)=v(in)
  meas dc vm_soi_fb WHEN v(out_soi_fb)=v(in)
  
  echo "----------------------------------------------------------"
  print vm_bulk vm_soi_bc vm_soi_fb
  echo "----------------------------------------------------------"
  
  plot v(out_bulk) v(out_soi_bc) v(out_soi_fb) title "VTC: Bulk vs. BSIM-SOI (Kartheek EC23I2006)" xlabel "Vin (V)" ylabel "Vout (V)"
.endc
.end

* Combined VTC Simulation: Bulk vs SOI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 DC 0.0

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
  dc Vin 0 1.0 0.001
  wrdata vtc_data.dat v(in) v(out_bulk) v(out_soi_bc) v(out_soi_fb)

  * Bulk Measurements
  meas dc voh_b FIND v(out_bulk) AT=0.0
  meas dc vol_b FIND v(out_bulk) AT=1.0
  meas dc vm_b  WHEN v(out_bulk)=v(in)
  let d_b = deriv(v(out_bulk))
  meas dc vil_b WHEN d_b=-1.0 CROSS=1
  meas dc vih_b WHEN d_b=-1.0 CROSS=2

  * SOI BC Measurements
  meas dc voh_sbc FIND v(out_soi_bc) AT=0.0
  meas dc vol_sbc FIND v(out_soi_bc) AT=1.0
  meas dc vm_sbc  WHEN v(out_soi_bc)=v(in)
  let d_sbc = deriv(v(out_soi_bc))
  meas dc vil_sbc WHEN d_sbc=-1.0 CROSS=1
  meas dc vih_sbc WHEN d_sbc=-1.0 CROSS=2

  * SOI FB Measurements
  meas dc voh_sfb FIND v(out_soi_fb) AT=0.0
  meas dc vol_sfb FIND v(out_soi_fb) AT=1.0
  meas dc vm_sfb  WHEN v(out_soi_fb)=v(in)
  let d_sfb = deriv(v(out_soi_fb))
  meas dc vil_sfb WHEN d_sfb=-1.0 CROSS=1
  meas dc vih_sfb WHEN d_sfb=-1.0 CROSS=2

  print voh_b vol_b vm_b vil_b vih_b
  print voh_sbc vol_sbc vm_sbc vil_sbc vih_sbc
  print voh_sfb vol_sfb vm_sfb vil_sfb vih_sfb
.endc
.end

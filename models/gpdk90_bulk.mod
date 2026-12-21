* ============================================================================
* 90nm Bulk CMOS Model Card (Generic 90nm Process / GPDK90 equivalent)
* Based on BSIM4 (ngspice LEVEL=54)
* Nominal VDD = 1.0V (or 1.2V), Nominal L = 90nm
* ============================================================================

.model nmos_bulk NMOS (
+ LEVEL    = 54
+ VERSION  = 4.5
+ BINUNIT  = 1
+ PARAMCHK = 1
+ MOBMOD   = 0
+ CAPMOD   = 2
*
* Process & Geometric Parameters
* -----------------------------
+ TOXE     = 2.2e-09
+ TOXM     = 2.2e-09
+ DTOX     = 0.0
+ EPSROX   = 3.9
+ XL       = 0.0
+ XW       = 0.0
+ LMIN     = 5.0e-08
+ LMAX     = 1.0e-05
+ WMIN     = 1.0e-07
+ WMAX     = 1.0e-04
*
* Threshold Voltage & Doping
* --------------------------
+ VTH0     = 0.250
+ K1       = 0.40
+ K2       = 0.01
+ K3       = 0.0
+ K3B      = 0.0
+ NFACTOR  = 1.40
+ VOFF     = -0.08
+ DVT0     = 1.5
+ DVT1     = 0.5
+ DVT2     = -0.03
+ NDEP     = 2.5e+18
+ NSD      = 1.0e+20
+ NGATE    = 1.0e+20
*
* Mobility & Velocity Saturation
* ------------------------------
+ U0       = 320.0
+ UA       = 1.0e-09
+ UB       = 1.2e-18
+ UC       = -4.0e-11
+ VSAT     = 9.5e+04
+ A0       = 1.0
+ AGS      = 0.1
+ B0       = 0.0
+ B1       = 0.0
+ KETA     = 0.02
+ A1       = 0.0
+ A2       = 1.0
*
* Series Resistance & DIBL
* ------------------------
+ RDSW     = 120.0
+ PRWG     = 0.0
+ PRWB     = 0.0
+ WR       = 1.0
+ ETA0     = 0.08
+ ETAB     = -0.02
+ DSUB     = 0.5
+ PCLM     = 1.2
+ PDIBL1   = 0.15
+ PDIBL2   = 0.005
+ PDIBLB   = 0.0
+ PSCBE1   = 4.0e+08
+ PSCBE2   = 1.0e-05
*
* Junction Capacitance (Bulk p-n Junction)
* ----------------------------------------
+ CJ       = 1.0e-03
+ CJSW     = 2.0e-10
+ CJSWG    = 1.5e-10
+ MJ       = 0.50
+ MJSW     = 0.33
+ MJSWG    = 0.33
+ PB       = 0.90
+ PBSW     = 0.90
+ PBSWG    = 0.90
*
* Gate Overlap & Fringing Capacitances
* ------------------------------------
+ CGSO     = 1.5e-10
+ CGDO     = 1.5e-10
+ CGBO     = 1.0e-11
+ CF       = 0.0
*
* Junction Leakage & Diode Parameters
* -----------------------------------
+ JS       = 1.0e-06
+ JSW      = 1.0e-11
)

.model pmos_bulk PMOS (
+ LEVEL    = 54
+ VERSION  = 4.5
+ BINUNIT  = 1
+ PARAMCHK = 1
+ MOBMOD   = 0
+ CAPMOD   = 2
*
* Process & Geometric Parameters
* -----------------------------
+ TOXE     = 2.2e-09
+ TOXM     = 2.2e-09
+ DTOX     = 0.0
+ EPSROX   = 3.9
+ XL       = 0.0
+ XW       = 0.0
+ LMIN     = 5.0e-08
+ LMAX     = 1.0e-05
+ WMIN     = 1.0e-07
+ WMAX     = 1.0e-04
*
* Threshold Voltage & Doping
* --------------------------
+ VTH0     = -0.250
+ K1       = 0.40
+ K2       = 0.01
+ K3       = 0.0
+ K3B      = 0.0
+ NFACTOR  = 1.40
+ VOFF     = -0.08
+ DVT0     = 1.5
+ DVT1     = 0.5
+ DVT2     = -0.03
+ NDEP     = 2.5e+18
+ NSD      = 1.0e+20
+ NGATE    = 1.0e+20
*
* Mobility & Velocity Saturation
* ------------------------------
+ U0       = 130.0
+ UA       = 1.5e-09
+ UB       = 1.5e-18
+ UC       = -4.0e-11
+ VSAT     = 8.0e+04
+ A0       = 1.0
+ AGS      = 0.1
+ B0       = 0.0
+ B1       = 0.0
+ KETA     = 0.02
+ A1       = 0.0
+ A2       = 1.0
*
* Series Resistance & DIBL
* ------------------------
+ RDSW     = 160.0
+ PRWG     = 0.0
+ PRWB     = 0.0
+ WR       = 1.0
+ ETA0     = 0.08
+ ETAB     = -0.02
+ DSUB     = 0.5
+ PCLM     = 1.2
+ PDIBL1   = 0.15
+ PDIBL2   = 0.005
+ PDIBLB   = 0.0
+ PSCBE1   = 4.0e+08
+ PSCBE2   = 1.0e-05
*
* Junction Capacitance (Bulk p-n Junction)
* ----------------------------------------
+ CJ       = 1.0e-03
+ CJSW     = 2.0e-10
+ CJSWG    = 1.5e-10
+ MJ       = 0.50
+ MJSW     = 0.33
+ MJSWG    = 0.33
+ PB       = 0.90
+ PBSW     = 0.90
+ PBSWG    = 0.90
*
* Gate Overlap & Fringing Capacitances
* ------------------------------------
+ CGSO     = 1.5e-10
+ CGDO     = 1.5e-10
+ CGBO     = 1.0e-11
+ CF       = 0.0
*
* Junction Leakage & Diode Parameters
* -----------------------------------
+ JS       = 1.0e-06
+ JSW      = 1.0e-11
)

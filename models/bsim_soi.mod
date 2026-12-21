* ============================================================================
* 90nm BSIM-SOI Model Card (Silicon-On-Insulator Technology)
* Based on BSIMSOI v4 (ngspice LEVEL=58 / LEVEL=10)
* Referenced to ngspice manual:
* https://nmg.gitlab.io/ngspice-manual/mosfets/mosfetmodels_nmos_pmos/bsimsoimodels_levels10,58,55,56,57.html
*
* Maintained FAIR COMPARISON with 90nm Bulk:
* Identical Gate Length (L=90nm), Gate Oxide (TOXE=2.2nm), Mobility (U0),
* VTH0 (+/- 0.25V), Overlap Capacitances, Series Resistance (RDSW).
* ============================================================================

.model nmos_soi NMOS (
+ LEVEL    = 58
+ VERSION  = 4.4
+ SOIMOD   = 0
+ SHMOD    = 0
+ BINUNIT  = 1
+ PARAMCHK = 1
+ MOBMOD   = 0
+ CAPMOD   = 2
*
* Process & Geometric Parameters
* -----------------------------
+ TOXE     = 2.2e-09
+ DTOX     = 0.0
+ EPSROX   = 3.9
+ TSI      = 4.0e-08
+ TBOX     = 1.0e-07
+ XL       = 0.0
+ XW       = 0.0
+ LMIN     = 5.0e-08
+ LMAX     = 1.0e-05
+ WMIN     = 1.0e-07
+ WMAX     = 1.0e-04
*
* Threshold Voltage & Body Parameters
* -----------------------------------
+ VTH0     = 0.250
+ K1       = 0.35
+ K2       = 0.01
+ K3       = 0.0
+ K3B      = 0.0
+ NFACTOR  = 1.30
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
+ ETA0     = 0.06
+ ETAB     = -0.01
+ DSUB     = 0.5
+ PCLM     = 1.2
+ PDIBL1   = 0.12
+ PDIBL2   = 0.005
+ PDIBLB   = 0.0
+ PSCBE1   = 4.0e+08
+ PSCBE2   = 1.0e-05
*
* SOI Parasitic & BOX Capacitances
* (Junction bottom replaced by thin BOX isolation)
* -----------------------------------------------
+ CBOX     = 3.45e-04
+ CGSO     = 1.5e-10
+ CGDO     = 1.5e-10
+ CGBO     = 1.0e-11
+ CF       = 0.0
*
* Body Parasitics / Impact Ionization
* -----------------------------------
+ RBODY    = 50.0
+ RSHB     = 100.0
)

.model pmos_soi PMOS (
+ LEVEL    = 58
+ VERSION  = 4.4
+ SOIMOD   = 0
+ SHMOD    = 0
+ BINUNIT  = 1
+ PARAMCHK = 1
+ MOBMOD   = 0
+ CAPMOD   = 2
*
* Process & Geometric Parameters
* -----------------------------
+ TOXE     = 2.2e-09
+ DTOX     = 0.0
+ EPSROX   = 3.9
+ TSI      = 4.0e-08
+ TBOX     = 1.0e-07
+ XL       = 0.0
+ XW       = 0.0
+ LMIN     = 5.0e-08
+ LMAX     = 1.0e-05
+ WMIN     = 1.0e-07
+ WMAX     = 1.0e-04
*
* Threshold Voltage & Body Parameters
* -----------------------------------
+ VTH0     = -0.250
+ K1       = 0.35
+ K2       = 0.01
+ K3       = 0.0
+ K3B      = 0.0
+ NFACTOR  = 1.30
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
+ ETA0     = 0.06
+ ETAB     = -0.01
+ DSUB     = 0.5
+ PCLM     = 1.2
+ PDIBL1   = 0.12
+ PDIBL2   = 0.005
+ PDIBLB   = 0.0
+ PSCBE1   = 4.0e+08
+ PSCBE2   = 1.0e-05
*
* SOI Parasitic & BOX Capacitances
* --------------------------------
+ CBOX     = 3.45e-04
+ CGSO     = 1.5e-10
+ CGDO     = 1.5e-10
+ CGBO     = 1.0e-11
+ CF       = 0.0
*
* Body Parasitics / Impact Ionization
* -----------------------------------
+ RBODY    = 50.0
+ RSHB     = 100.0
)

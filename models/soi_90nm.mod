* ============================================================================
* 90nm BSIM-SOI Model Card (Silicon-On-Insulator Technology)
* BSIMSOI v4 (ngspice LEVEL=10 / LEVEL=58)
* Maintained FAIR COMPARISON with 90nm Bulk:
* L = 90nm, VDD = 1.0V, TOX = 2.2nm, VTH0 = +/-0.25V, U0 matched, VSAT matched.
* ============================================================================

.model nmos_soi NMOS Level=10
+ MOBMOD  = 0             SHMOD    = 0           CAPMOD   = 2
+ SOIMOD  = 0             IGBMOD   = 0           IGCMOD   = 0
+ RDSMOD  = 0
+ TNOM    = 27            TOX      = 2.2e-9      TSI      = 40e-9
+ TBOX    = 100e-9        TOXM     = 2.2e-9      VTH0     = 0.250
+ NCH     = 2.5e18        NSUB     = 1e16
+ RBODY   = 50.0          RBSH     = 100.0
+ LINT    = 0             LLN      = 1            LW       = 0
+ LWN     = 0             LWL      = 0       
+ WINT    = 0             WLN      = 1            WW       = 0
+ WWN     = 1             WWL      = 0            
+ CDSC    = 1.3           CDSCB    = 0.004        CDSCD    = 0.1
+ CIT     = 0.0           NFACTOR  = 1.40         XJ       = 4.0e-08          
+ VSAT    = 9.5e+04       AT       = 28000             
+ A0      = 1.0           AGS      = 0.1          A1       = 0
+ A2      = 1.0           KETA     = 0.02         KETAS    = 0.02
+ NGATE   = 1.0e+20
+ K1      = 0.40          K2       = 0.01         K3       = 0.0
+ K3B     = 0.0           W0       = 0.0
+ DVT0    = 1.5           DVT1     = 0.5          DVT2     = -0.03
+ DVT0W   = 0             DVT1W    = 0            DVT2W    = 0   
+ DROUT   = 1.0           DSUB     = 0.5
+ UA      = 1.0e-09       UB       = 1.2e-18      UC       = -4.0e-11
+ U0      = 320.0
+ VOFF    = -0.08         DELTA    = 0.01
+ RDSW    = 120.0         PRWG     = 0            PRWB     = 0
+ ETA0    = 0.08          ETAB     = -0.02        PCLM     = 1.2
+ CGSO    = 1.5e-10       CGDO     = 1.5e-10      CGSL     = 1.5e-10
+ CF      = 0.0           CGDL     = 1.5e-10      CKAPPA   = 2.0
+ CJSWG   = 1.0e-11       CJSWGD   = 1.0e-11

.model pmos_soi PMOS Level=10
+ MOBMOD  = 0             SHMOD    = 0           CAPMOD   = 2
+ SOIMOD  = 0             IGBMOD   = 0           IGCMOD   = 0
+ RDSMOD  = 0
+ TNOM    = 27            TOX      = 2.2e-9      TSI      = 40e-9
+ TBOX    = 100e-9        TOXM     = 2.2e-9      VTH0     = -0.250
+ NCH     = 2.5e18        NSUB     = 1e16
+ RBODY   = 50.0          RBSH     = 100.0
+ LINT    = 0             LLN      = 1            LW       = 0
+ LWN     = 0             LWL      = 0       
+ WINT    = 0             WLN      = 1            WW       = 0
+ WWN     = 1             WWL      = 0            
+ CDSC    = 1.3           CDSCB    = 0.004        CDSCD    = 0.1
+ CIT     = 0.0           NFACTOR  = 1.40         XJ       = 4.0e-08          
+ VSAT    = 8.0e+04       AT       = 28000             
+ A0      = 1.0           AGS      = 0.1          A1       = 0
+ A2      = 1.0           KETA     = 0.02         KETAS    = 0.02
+ NGATE   = 1.0e+20
+ K1      = 0.40          K2       = 0.01         K3       = 0.0
+ K3B     = 0.0           W0       = 0.0
+ DVT0    = 1.5           DVT1     = 0.5          DVT2     = -0.03
+ DVT0W   = 0             DVT1W    = 0            DVT2W    = 0   
+ DROUT   = 1.0           DSUB     = 0.5
+ UA      = 1.5e-09       UB       = 1.5e-18      UC       = -4.0e-11
+ U0      = 135.0
+ VOFF    = -0.08         DELTA    = 0.01
+ RDSW    = 160.0         PRWG     = 0            PRWB     = 0
+ ETA0    = 0.08          ETAB     = -0.02        PCLM     = 1.2
+ CGSO    = 1.5e-10       CGDO     = 1.5e-10      CGSL     = 1.5e-10
+ CF      = 0.0           CGDL     = 1.5e-10      CKAPPA   = 2.0
+ CJSWG   = 1.0e-11       CJSWGD   = 1.0e-11

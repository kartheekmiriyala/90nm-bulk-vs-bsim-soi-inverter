# 90 nm Bulk CMOS vs. BSIM-SOI Inverter Comparative Analysis — Technical Report

> **Simulators:** `ngspice-47` (`BSIM4` Level 54 / `BSIM-SOI` Level 58) & Cadence Virtuoso ADE L (`gpdk090`) | **[Download Printable PDF Report](./Inverter_Comparative_Analysis_Report_Kartheek.pdf)**

---

## 1. Executive Summary & Iso-Dimension Benchmark Setup

This engineering evaluation compares complementary CMOS inverters implemented across **90 nm Bulk CMOS (`BSIM4` Level 54)** and **90 nm Silicon-On-Insulator (`BSIM-SOI` Level 58)** in both **Body-Contacted (`SOI-BC`)** and **Floating-Body (`SOI-FB`)** configurations under identical physical geometries and bias constraints:

| Design Parameter | Symbol | Controlled Value | Engineering Justification |
| :--- | :---: | :---: | :--- |
| **Supply Voltage** | `VDD` | `1.0 V` | Constant electric-field supply bias |
| **Nominal Gate Length** | `L` | `90 nm` | Identical carrier transit distance |
| **NMOS / PMOS Width** | `Wn / Wp` | `180 nm / 360 nm` (`beta = 2.0`) | Symmetric pull-up / pull-down mobility ratio |
| **Gate Dielectric** | `TOXE` | `2.2 nm` ($\mathrm{SiO}_2$) | Matched gate capacitive coupling (`Cox`) |
| **SOI Silicon Film / BOX** | `TSI / TBOX` | `40 nm / 100 nm` | Partially depleted SOI channel over Buried Oxide |
| **Threshold & Resistance** | `VTH0 / RDSW` | `+/- 0.250 V / 120 Ohm-um` | Fair DC inversion and parasitic contact resistance |
| **Output Load Capacitance** | `CL` | `5.0 fF` nominal (`1 - 20 fF` sweep) | Intrinsic-to-interconnect fanout loading range |

---

## 2. Circuit Topologies & Cadence Baseline

| Cadence Virtuoso GPDK 90 nm Schematic | Raw `ngspice-47` VTC Overlay (`dc1`) |
| :---: | :---: |
| ![Cadence Virtuoso gpdk090 Schematic](../plots_gui/cadence_gpdk90_inverter_schematic.png) | ![ngspice Raw DC VTC Waveform](../plots_gui/gui_waveform_vtc.png) |

- **Bulk 4-Terminal CMOS:** Reverse-biased drain-well and drain-substrate p-n junctions create bottom-plate (`CJ`) and sidewall perimeter (`CJSW`) depletion capacitances loading the output node.
- **BSIM-SOI (`SOI-BC` vs. `SOI-FB`):** Placing source/drain diffusions atop a `100 nm` $\mathrm{SiO}_2$ Buried Oxide (`TBOX`) eliminates substrate sidewall junctions and reduces drain junction capacitance by `>3x`. Connecting the 5th body node (`SOI-BC`) fixes body potential deterministically; leaving it floating (`SOI-FB`) enables dynamic gate-to-body forward biasing during transitions.

---

## 3. DC Voltage Transfer Characteristics (VTC) & Noise Margins

| DC VTC Metric (`VDD = 1.0 V`) | Bulk 90 nm | SOI-BC | SOI-FB | Verification Source |
| :--- | :---: | :---: | :---: | :--- |
| **Output High / Low (`VOH / VOL`)** | `1.000 V / 9.81 nV` | `1.000 V / 30.1 nV` | `1.000 V / 109 nV` | Full rail-to-rail swing (`data/vtc_data.dat`) |
| **Switching Threshold (`VM`)** | `0.4930 V` | `0.4420 V` | `0.4400 V` | Near `VDD/2` (`0.50 V`) |
| **Noise Margin Low (`NML`)** | `0.4590 V` | `0.3770 V` | `0.3430 V` | Extracted from `dVout/dVin = -1` |
| **Noise Margin High (`NMH`)** | `0.4730 V` | `0.5080 V` | `0.4780 V` | `+7.4%` higher `NMH` in `SOI-BC` |
| **Peak Small-Signal Gain** | `-28.1 V/V` | `-20.6 V/V` | `-11.9 V/V` | Numerical `dVout/dVin` from `vtc_data.dat` |

![DC VTC and Small-Signal Gain Comparison](../plots/vtc_comparison.png)

---

## 4. Transient Switching Delay, Power, PDP & EDP (`500 MHz`, `CL = 5 fF`)

| Timing & Energy Metric | Bulk 90 nm | SOI-BC | SOI-FB | Gain vs. Bulk |
| :--- | :---: | :---: | :---: | :--- |
| **Rise Time (`tr`, 10–90%)** | `275.27 ps` | `130.70 ps` | `86.13 ps` | `2.11x` (`BC`) / `3.20x` (`FB`) faster |
| **Fall Time (`tf`, 90–10%)** | `215.39 ps` | `95.26 ps` | `79.86 ps` | `2.26x` (`BC`) / `2.70x` (`FB`) faster |
| **Propagation Delay (`tpHL / tpLH`)** | `126.77 / 161.94 ps` | `57.14 / 75.51 ps` | `45.52 / 47.77 ps` | Symmetrical low-skew switching in SOI |
| **Average Delay (`tp`)** | **`144.36 ps`** | **`66.32 ps`** | **`46.64 ps`** | **`2.18x` (`BC`) / `3.10x` (`FB`) faster** |
| **Total Dynamic Power (`Pavg`)** | `2.904 uW` | `2.734 uW` | `2.736 uW` | `-5.9%` lower switching current |
| **Power-Delay Product (`PDP`)** | `0.419 fJ` | `0.181 fJ` | `0.128 fJ` | **`-56.8%` (`BC`) / `-69.5%` (`FB`)** |
| **Energy-Delay Product (`EDP`)** | `6.05e-26 J*s` | `1.20e-26 J*s` | `5.95e-27 J*s` | **`5.04x` (`BC`) / `10.17x` (`FB`) better** |

| Transient Pulse Waveform Comparison (`CL = 5 fF`) | Metrics Summary Bar Chart |
| :---: | :---: |
| ![Transient Waveform Comparison](../plots/transient_comparison.png) | ![Metrics Summary Bar Chart](../plots/metrics_bar_chart.png) |

---

## 5. Load Capacitance Sensitivity (`CL = 1.0 - 20.0 fF`)

| Load `CL` (fF) | Bulk Delay (ps) | SOI-BC Delay (ps) | SOI-FB Delay (ps) | Speedup vs. Bulk |
| :---: | :---: | :---: | :---: | :---: |
| `1.0 fF` | `51.60 ps` | `22.07 ps` | `16.05 ps` | `2.34x` (`BC`) / `3.21x` (`FB`) |
| `2.0 fF` | `74.94 ps` | `33.35 ps` | `23.84 ps` | `2.25x` (`BC`) / `3.14x` (`FB`) |
| `5.0 fF` | `144.36 ps` | `66.32 ps` | `46.64 ps` | `2.18x` (`BC`) / `3.10x` (`FB`) |
| `10.0 fF` | `259.71 ps` | `120.85 ps` | `84.38 ps` | `2.15x` (`BC`) / `3.08x` (`FB`) |
| `20.0 fF` | `461.86 ps` | `229.68 ps` | `159.83 ps` | `2.01x` (`BC`) / `2.89x` (`FB`) |

![Load Capacitance Sensitivity Plot](../plots/cl_vs_delay_pdp.png)

---

## 6. Device Physics Takeaways

1. **BOX Dielectric Isolation:** Eliminating substrate sidewall depletion capacitance (`CJSW -> 0`) and reducing bottom junction capacitance via the `100 nm` Buried Oxide cuts nominal `5 fF` delay by `>54%` (`144.36 -> 66.32 ps`).
2. **Floating-Body Dynamic Overdrive:** In `SOI-FB`, positive gate-to-body capacitive coupling momentarily elevates `VBS > 0` during switching, lowering instantaneous `VTH` and achieving `46.64 ps` delay (`3.10x` over Bulk) at the cost of floating-body history effects and lower DC voltage gain (`-11.9` vs. `-28.1 V/V`).
3. **Deterministic High-Speed Design (`SOI-BC`):** Tying the 5th body terminal removes history-dependent jitter while preserving a `2.18x` speedup and `5.04x` better EDP.

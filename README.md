# 90 nm Bulk CMOS vs. BSIM-SOI Inverter Comparative Analysis

Iso-dimension compact-model and circuit-level benchmark comparing **Generic 90 nm Bulk CMOS** (`BSIM4` Level 54) against **90 nm Silicon-On-Insulator (`BSIM-SOI` Level 58)** in both **Body-Contacted (`SOI-BC`)** and **Floating-Body (`SOI-FB`)** topologies using `ngspice-47`, Python automation, and a Cadence Virtuoso `gpdk090` reference baseline.

- **[Full Technical Report (Markdown)](./docs/REPORT.md)** | **[Printable PDF Report](./docs/Inverter_Comparative_Analysis_Report_Kartheek.pdf)**

---

## Controlled Technology Specifications & Headline Benchmark

All geometries and bias conditions are locked across all three architectures: `L = 90 nm`, `Wn = 180 nm`, `Wp = 360 nm` (`beta = 2.0`), `TOXE = 2.2 nm`, `VDD = 1.0 V`, nominal `CL = 5 fF` (swept `1 - 20 fF`), with `TSI = 40 nm` and `TBOX = 100 nm` for SOI.

| Performance Metric (`VDD = 1.0 V`, `CL = 5 fF`) | GPDK 90 nm Bulk (`BSIM4`) | BSIM-SOI Body-Contacted | BSIM-SOI Floating-Body | Engineering Gain vs. Bulk |
| :--- | :---: | :---: | :---: | :--- |
| **Average Propagation Delay (`tp`)** | `144.36 ps` | `66.32 ps` | `46.64 ps` | **`2.18x` (`BC`) / `3.10x` (`FB`) faster** |
| **Rise / Fall Time (`tr / tf`)** | `275.27 / 215.39 ps` | `130.70 / 95.26 ps` | `86.13 / 79.86 ps` | **`2.11x–3.20x` faster edges** |
| **Delay Skew (`|tpLH - tpHL|`)** | `35.17 ps` | `18.37 ps` | `2.25 ps` | Nearly symmetric pull-up/pull-down |
| **Switching Threshold (`VM`) & Peak Gain** | `0.493 V` / `-28.1` | `0.442 V` / `-20.6` | `0.440 V` / `-11.9` | Extracted from `dc` VTC sweep |
| **Dynamic Power (`Pavg` @ 500 MHz)** | `2.904 uW` | `2.734 uW` | `2.736 uW` | **`-5.9%` lower switching power** |
| **Power-Delay Product (`PDP`)** | `0.419 fJ` | `0.181 fJ` | `0.128 fJ` | **`-56.8%` (`BC`) / `-69.5%` (`FB`) energy** |
| **Energy-Delay Product (`EDP`)** | `6.05e-26 J*s` | `1.20e-26 J*s` | `5.95e-27 J*s` | **`5.04x` (`BC`) / `10.17x` (`FB`) better** |

---

## Visual Benchmark Showcase

| DC Voltage Transfer & Gain (`VTC`) | Transient Switching Response (`CL = 5 fF`) |
| :---: | :---: |
| ![VTC and Small-Signal Gain Comparison](./plots/vtc_comparison.png) | ![Transient Pulse Comparison](./plots/transient_comparison.png) |

| Load Capacitance Sweep (`CL = 1 - 20 fF`) | Comprehensive Delay, Power & Energy Metrics |
| :---: | :---: |
| ![Load Capacitance Sweep](./plots/cl_vs_delay_pdp.png) | ![Comprehensive Metrics Bar Chart](./plots/metrics_bar_chart.png) |

| Cadence Virtuoso `gpdk090` Baseline Schematic | Raw `ngspice-47` Transient Viewer (`tran1`) |
| :---: | :---: |
| ![Cadence Virtuoso Schematic](./plots_gui/cadence_gpdk90_inverter_schematic.png) | ![ngspice Transient GUI Capture](./plots_gui/gui_waveform_tran.png) |

---

## Repository Structure

```text
90nm-bulk-vs-bsim-soi-inverter/
├── docs/          # Browser-viewable visual REPORT.md + printable PDF report
├── models/        # BSIM4 90nm bulk and BSIM-SOI v4.4 (LEVEL 58) model cards
├── spice/         # Combined & standalone ngspice netlists + CL sweep scripts
├── scripts/       # Python simulation orchestrators & matplotlib figure builders
├── data/          # Verified DC VTC and transient .dat waveform outputs
├── plots/         # High-DPI benchmark comparison plots
└── plots_gui/     # Authentic Cadence Virtuoso & ngspice GUI captures
```

---

## Companion Portfolio Repositories
- **Device & Process TCAD:** [`mosfet-modeling-in-tcad`](https://github.com/kartheekmiriyala/mosfet-modeling-in-tcad) — 2-D/3-D Sentaurus TCAD (`SDE`, `SWB`, `DIBL`, `AC C-V`, `SProcess`) + FDSOI cryogenic references.
- **Flagship 3-D GAA Architecture:** [`stacked-gaa-nanosheet-jlfet-tcad`](https://github.com/kartheekmiriyala/stacked-gaa-nanosheet-jlfet-tcad) ([Interactive 3-D Explorer](https://kartheekmiriyala.github.io/stacked-gaa-nanosheet-jlfet-tcad/)) — Vertically stacked GAA poly-Si nanosheet p-JLFET model & *IEEE JEDS* benchmark.

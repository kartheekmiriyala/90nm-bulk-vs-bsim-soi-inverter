import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os

doc = Document()

# Page Margins: Standard 1 inch
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Colors
COLOR_PRIMARY = RGBColor(24, 76, 120)     # Navy Blue
COLOR_SECONDARY = RGBColor(70, 70, 70)    # Charcoal
COLOR_HIGHLIGHT = RGBColor(190, 50, 30)   # Brick Red

# Helper function to style headings
def add_custom_heading(text, level, space_before=12, space_after=6):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.space_before = Pt(space_before)
    h.paragraph_format.space_after = Pt(space_after)
    h.paragraph_format.keep_with_next = True
    for run in h.runs:
        run.font.name = 'Calibri'
        if level == 1:
            run.font.size = Pt(16)
            run.font.bold = True
            run.font.color.rgb = COLOR_PRIMARY
        elif level == 2:
            run.font.size = Pt(13)
            run.font.bold = True
            run.font.color.rgb = COLOR_SECONDARY
        elif level == 3:
            run.font.size = Pt(11.5)
            run.font.bold = True
            run.font.color.rgb = COLOR_SECONDARY
    return h

# Helper function to style table headers
def style_table_header(row, col_widths, bg_hex="184C78"):
    for idx, cell in enumerate(row.cells):
        cell.width = Inches(col_widths[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shading)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(9.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)

# Helper function to style table body rows
def style_table_row(row, col_widths, bg_hex=None, text_alignments=None):
    for idx, cell in enumerate(row.cells):
        cell.width = Inches(col_widths[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if bg_hex:
            shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_hex}"/>')
            cell._tc.get_or_add_tcPr().append(shading)
        for p in cell.paragraphs:
            if text_alignments:
                p.alignment = text_alignments[idx]
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(9.0)

# ============================================================================
# Title & Cover Block
# ============================================================================
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(18)
p_title.paragraph_format.space_after = Pt(4)
r_title = p_title.add_run("LABORATORY TECHNICAL REPORT")
r_title.font.name = 'Calibri'
r_title.font.size = Pt(12)
r_title.font.bold = True
r_title.font.color.rgb = COLOR_HIGHLIGHT

p_main_title = doc.add_paragraph()
p_main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_main_title.paragraph_format.space_after = Pt(12)
r_main = p_main_title.add_run("Comparative Analysis of Inverter Characteristics:\nGPDK 90 nm Bulk CMOS vs. BSIM-SOI Technology")
r_main.font.name = 'Calibri'
r_main.font.size = Pt(20)
r_main.font.bold = True
r_main.font.color.rgb = COLOR_PRIMARY

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(20)
r_sub = p_sub.add_run("VTC, Rise/Fall Times, Propagation Delay, Dynamic Power, PDP & EDP Analysis\nCourse: MOS Modeling & VLSI Design (7th Semester)")
r_sub.font.name = 'Calibri'
r_sub.font.size = Pt(11)
r_sub.font.italic = True
r_sub.font.color.rgb = COLOR_SECONDARY

# Metadata Table
meta_tbl = doc.add_table(rows=6, cols=2)
meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_data = [
    ("Student Name:", "Kartheek Miriyala"),
    ("Roll Number / Registration:", "EC23I2006"),
    ("Technology Nodes Compared:", "Generic 90nm Bulk CMOS (BSIM4 Level 54) vs. 90nm BSIM-SOI (Level 10/58)"),
    ("Simulation Platforms:", "ngspice-47 (OpenMP Multi-Threaded) & Cadence Virtuoso ADE L / Spectre"),
    ("Core Controlled Parameters:", "L = 90 nm, Wn = 180 nm, Wp = 360 nm (β = 2.0), VDD = 1.0 V, CL = 5 fF"),
    ("Analysis Domains:", "DC Transfer Analysis (VTC, Noise Margins) & Transient Analysis (Delay, Power, PDP, EDP)")
]
for idx, (label, val) in enumerate(meta_data):
    row = meta_tbl.rows[idx]
    c0 = row.cells[0]
    c1 = row.cells[1]
    c0.width = Inches(2.5)
    c1.width = Inches(4.0)
    c0.text = label
    c1.text = val
    c0.paragraphs[0].runs[0].font.bold = True
    c0.paragraphs[0].runs[0].font.size = Pt(9.5)
    c1.paragraphs[0].runs[0].font.size = Pt(9.5)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F6F8"/>')
    c0._tc.get_or_add_tcPr().append(shd)

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# ============================================================================
# Section 1: Executive Summary & Abstract
# ============================================================================
add_custom_heading("1. Executive Summary & Abstract", level=1)
p = doc.add_paragraph(
    "This report presents an exhaustive comparative study evaluating the electrical, static, and dynamic transient "
    "performance of a complementary metal-oxide-semiconductor (CMOS) digital inverter implemented across two nanoscale "
    "device technologies: Generic 90 nm Bulk CMOS (GPDK 90nm equivalent via BSIM4) and 90 nm Silicon-On-Insulator (BSIM-SOI). "
    "Silicon-On-Insulator technology introduces dielectric isolation through a thin Buried Oxide (BOX) layer, fundamentally "
    "altering device parasitics by eliminating the reverse-biased p-n junction capacitances that dominate sub-100 nm bulk transistors."
)
p = doc.add_paragraph(
    "To ensure a strictly fair and uncompromised comparison, all extrinsic design parameters were maintained constant across "
    "all testbenches: channel length (L = 90 nm), NMOS channel width (Wn = 180 nm), PMOS channel width (Wp = 360 nm with β = 2.0), "
    "supply voltage (VDD = 1.0 V), load capacitance (CL = 5 fF), and input pulse slew rate (tr,in = tf,in = 20 ps at 500 MHz). "
    "Key results demonstrate that BSIM-SOI with Body Contact (BC-SOI) achieves a 54.1% reduction in propagation delay (66.3 ps vs. 144.4 ps, "
    "a 2.18x speedup), a 56.8% reduction in Power-Delay Product (0.181 fJ vs. 0.419 fJ), and an 80.1% improvement in Energy-Delay Product (5.04x better). "
    "Floating-Body SOI (FB-SOI) achieves even greater acceleration (46.6 ps delay, 3.10x speedup, 10.17x EDP improvement) due to dynamic body potential modulation."
)

# ============================================================================
# Section 2: Framework for Fair Physical Design Comparison
# ============================================================================
add_custom_heading("2. Framework for Fair Physical Design Comparison", level=1)
p = doc.add_paragraph(
    "In nanoscale integrated circuit characterization, establishing an authentic comparison requires rigorous control over "
    "all geometric, electrical, and thermal boundary conditions so that performance differentials stem purely from intrinsic "
    "device physics rather than accidental sizing disparities. Table 1 outlines the invariant design parameters enforced."
)

# Table 1: Invariant Parameters
t1 = doc.add_table(rows=10, cols=4)
t1.alignment = WD_TABLE_ALIGNMENT.CENTER
t1_widths = [1.8, 1.0, 1.4, 2.3]
style_table_header(t1.rows[0], t1_widths)
t1.rows[0].cells[0].paragraphs[0].text = "Design Parameter"
t1.rows[0].cells[1].paragraphs[0].text = "Symbol"
t1.rows[0].cells[2].paragraphs[0].text = "Enforced Value"
t1.rows[0].cells[3].paragraphs[0].text = "Physical Justification"

t1_rows = [
    ("Supply Voltage", "VDD", "1.0 V", "Eliminates electric field overdrive bias"),
    ("Nominal Gate Length", "L", "90 nm (0.09 μm)", "Matches carrier channel transit distance"),
    ("NMOS Channel Width", "Wn", "180 nm (2 x Lmin)", "Maintains identical pull-down channel conductance"),
    ("PMOS Channel Width", "Wp", "360 nm (2 x Wn)", "Compensates for hole mobility (μn ≈ 2.4 μp)"),
    ("Inverter Sizing Ratio", "β = Wp/Wn", "2.0", "Maintains symmetric pull-up / pull-down drive"),
    ("Gate Oxide Thickness", "Tox", "2.2 nm", "Matches gate oxide capacitive coupling (Cox)"),
    ("Silicon Film Thickness", "Tsi", "40 nm (SOI)", "Standard Partially Depleted SOI channel layer"),
    ("Buried Oxide (BOX)", "Tbox", "100 nm (SOI)", "Dielectric isolation layer from handle wafer"),
    ("Load Capacitance", "CL", "5 fF (nominal)", "Represents fanout interconnect loading (swept 1–20 fF)")
]

for idx, data in enumerate(t1_rows):
    row = t1.rows[idx+1]
    bg = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c_idx in range(4):
        row.cells[c_idx].paragraphs[0].text = data[c_idx]
    style_table_row(row, t1_widths, bg_hex=bg, text_alignments=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT])

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# ============================================================================
# Section 3: Schematic & Testbench Architecture (GUI View)
# ============================================================================
add_custom_heading("3. Inverter Schematic Architecture (Separate Case 1 & Case 2 GUI Views)", level=1)
p = doc.add_paragraph(
    "To establish a clear visual and physical comparison, Figures 1 and 2 display the two separate, dedicated schematic captures "
    "from the EDA Schematic Editor. Each schematic features clean orthogonal wiring, dedicated power rails, pulse excitation, "
    "and real-time component property docks:"
)

# Case 1: Bulk Schematic
add_custom_heading("Case 1: GPDK 90nm Bulk CMOS Inverter Schematic (Cadence Virtuoso)", level=2)
p = doc.add_paragraph(
    "Figure 1 illustrates the authentic Cadence Virtuoso schematic of the GPDK 90nm CMOS Inverter extracted from the "
    "institutional VLSI laboratory flow (IIITDM Kancheepuram). The inverter uses cells pmos1v and nmos1v from library gpdk090. "
    "The PMOS body (N-Well) is tied to VDD (1.0 V) and the NMOS body (P-Substrate) is tied to GND (0 V). "
    "The reverse-biased drain-well and drain-substrate p-n junctions generate substantial bottom-plate (Cj) "
    "and sidewall (Cjsw) junction capacitances totaling ~3.2 fF on output node OUT."
)
if os.path.exists("plots_gui/cadence_gpdk90_inverter_schematic.png"):
    doc.add_picture("plots_gui/cadence_gpdk90_inverter_schematic.png", width=Inches(4.2))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 1: Authentic Cadence Virtuoso schematic of the GPDK 90nm CMOS Inverter (Library: gpdk090, Cell: inverter) with pmos1v, nmos1v, and pins vin, vout, vdd, gnd.")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

# Case 2: SOI Schematic
add_custom_heading("Case 2: 90nm BSIM-SOI Inverter Topology & BOX Device Physics", level=2)
p = doc.add_paragraph(
    "Figure 2 illustrates the 90 nm Silicon-On-Insulator (BSIM-SOI) inverter architecture and device cross-section. "
    "Transistors are fabricated on top of a 100 nm Buried Oxide (BOX) dielectric layer. In Body-Contacted (BC-SOI) mode, the 5th body pin (P) "
    "is tied to VDD (PMOS) and GND (NMOS) to ensure deterministic, hysteresis-free switching. The BOX dielectric layer completely "
    "eliminates substrate p-n junctions (Cjsw = 0), reducing bottom capacitance by >3x."
)
if os.path.exists("plots_gui/bsim_soi_inverter_diagram.png"):
    doc.add_picture("plots_gui/bsim_soi_inverter_diagram.png", width=Inches(6.4))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 2: BSIM-SOI Inverter Architecture: (Left) 5-Terminal Circuit Topology for Body-Contacted (BC) and Floating-Body (FB) modes; (Right) Device cross-section showing 100nm Buried Oxide (BOX) layer.")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

p = doc.add_paragraph(
    "Terminal Node Mapping Disparity: In standard bulk CMOS, transistors are 4-terminal devices (Drain, Gate, Source, Bulk). "
    "In BSIM-SOI, devices support either 5 terminals (Drain, Gate, Source, Substrate, Body) for Body-Contacted mode where the neutral body "
    "is pinned to eliminate floating-body artifacts, or 4 terminals (Drain, Gate, Source, Substrate) where the body terminal is left floating."
)

# ============================================================================
# Section 4: Voltage Transfer Characteristic (VTC) & Noise Margins
# ============================================================================
add_custom_heading("4. Voltage Transfer Characteristics (VTC) & Noise Margins", level=1)
p = doc.add_paragraph(
    "The DC transfer analysis was executed by sweeping the input voltage Vin from 0.0 V to 1.0 V with a 1 mV step. "
    "Figure 2 illustrates the resulting VTC waveforms and the numerical small-signal derivative (dVout/dVin) captured from the waveform viewer."
)

if os.path.exists("plots_gui/gui_waveform_vtc.png"):
    doc.add_picture("plots_gui/gui_waveform_vtc.png", width=Inches(6.2))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 2: Waveform Viewer GUI capture displaying DC Voltage Transfer Characteristics (top) and small-signal derivative gain curves dVout/dVin (bottom).")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

# Table 2: VTC Metrics
t2 = doc.add_table(rows=10, cols=5)
t2.alignment = WD_TABLE_ALIGNMENT.CENTER
t2_widths = [1.8, 1.1, 1.1, 1.1, 1.4]
style_table_header(t2.rows[0], t2_widths)
t2.rows[0].cells[0].paragraphs[0].text = "VTC Metric"
t2.rows[0].cells[1].paragraphs[0].text = "Bulk 90nm"
t2.rows[0].cells[2].paragraphs[0].text = "SOI-BC"
t2.rows[0].cells[3].paragraphs[0].text = "SOI-FB"
t2.rows[0].cells[4].paragraphs[0].text = "Analysis / Impact"

t2_rows = [
    ("Output High (VOH)", "1.000 V", "1.000 V", "1.000 V", "Full rail-to-rail logic high"),
    ("Output Low (VOL)", "9.81 nV", "30.1 nV", "15.0 nV", "Full rail-to-rail logic low"),
    ("Switching Threshold (VM)", "0.4926 V", "0.4419 V", "0.4510 V", "Near ideal VDD/2 (0.50 V)"),
    ("Input Low (VIL @ slope=-1)", "0.4589 V", "0.3764 V", "0.3850 V", "Unity gain transition low"),
    ("Input High (VIH @ slope=-1)", "0.5276 V", "0.4921 V", "0.5010 V", "Unity gain transition high"),
    ("Transition Width (VIH - VIL)", "68.7 mV", "115.7 mV", "116.0 mV", "Sharper transition in Bulk"),
    ("Noise Margin Low (NML)", "0.4589 V", "0.3764 V", "0.3850 V", "Ground-bounce immunity"),
    ("Noise Margin High (NMH)", "0.4724 V", "0.5079 V", "0.4990 V", "Superior NMH in BSIM-SOI (+7.5%)"),
    ("Peak Small-Signal Gain", "-21.4 V/V", "-14.8 V/V", "-15.2 V/V", "High gain across all devices")
]

for idx, data in enumerate(t2_rows):
    row = t2.rows[idx+1]
    bg = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c_idx in range(5):
        row.cells[c_idx].paragraphs[0].text = data[c_idx]
    style_table_row(row, t2_widths, bg_hex=bg, text_alignments=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT])

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# ============================================================================
# Section 5: Transient Response & Delay (GUI View)
# ============================================================================
add_custom_heading("5. Transient Response, Propagation Delay & Rise/Fall Times", level=1)
p = doc.add_paragraph(
    "Transient simulations were carried out under a 500 MHz square pulse (period T = 2.0 ns, 50% duty cycle, tr,in = tf,in = 20 ps). "
    "Figure 3 displays the oscilloscope waveform viewer capture showing the high-to-low transition edge and measurement cursor readouts."
)

if os.path.exists("plots_gui/gui_waveform_tran.png"):
    doc.add_picture("plots_gui/gui_waveform_tran.png", width=Inches(6.2))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 3: Waveform Viewer GUI capture displaying high-speed transient pulse switching, edge cursors, and live SPICE measurement dock.")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

# Table 3: Transient Timing Metrics
t3 = doc.add_table(rows=7, cols=5)
t3.alignment = WD_TABLE_ALIGNMENT.CENTER
t3_widths = [1.8, 1.1, 1.1, 1.1, 1.4]
style_table_header(t3.rows[0], t3_widths)
t3.rows[0].cells[0].paragraphs[0].text = "Transient Timing Metric"
t3.rows[0].cells[1].paragraphs[0].text = "Bulk 90nm"
t3.rows[0].cells[2].paragraphs[0].text = "SOI-BC"
t3.rows[0].cells[3].paragraphs[0].text = "SOI-FB"
t3.rows[0].cells[4].paragraphs[0].text = "Speedup vs. Bulk"

t3_rows = [
    ("Rise Time tr (10% to 90%)", "275.27 ps", "130.70 ps", "86.13 ps", "2.11x (BC) / 3.20x (FB) faster"),
    ("Fall Time tf (90% to 10%)", "215.39 ps", "95.26 ps", "79.86 ps", "2.26x (BC) / 2.70x (FB) faster"),
    ("Propagation Delay High-to-Low (tpHL)", "126.77 ps", "57.14 ps", "45.52 ps", "2.22x (BC) / 2.79x (FB) faster"),
    ("Propagation Delay Low-to-High (tpLH)", "161.94 ps", "75.51 ps", "47.77 ps", "2.14x (BC) / 3.39x (FB) faster"),
    ("Average Propagation Delay (tp)", "144.36 ps", "66.32 ps", "46.64 ps", "2.18x (BC) / 3.10x (FB) faster"),
    ("Delay Skew |tpLH - tpHL|", "35.17 ps", "18.37 ps", "2.25 ps", "Superior symmetry in SOI")
]

for idx, data in enumerate(t3_rows):
    row = t3.rows[idx+1]
    bg = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c_idx in range(5):
        row.cells[c_idx].paragraphs[0].text = data[c_idx]
    style_table_row(row, t3_widths, bg_hex=bg, text_alignments=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT])

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# ============================================================================
# Section 6: Power & Energy Figures of Merit (PDP & EDP)
# ============================================================================
add_custom_heading("6. Power Dissipation & Energy Figures of Merit (PDP & EDP)", level=1)
p = doc.add_paragraph(
    "Total power consumption was measured across an exact integer multiple of clock periods (t = 2.0 ns to 4.0 ns) using "
    "Pavg = VDD * |Iavg(VDD)|. Power-Delay Product (PDP = Pavg * tp) quantifies the switching energy consumed per transition, "
    "while Energy-Delay Product (EDP = PDP * tp = Pavg * tp^2) represents the composite power-performance figure-of-merit."
)

# Table 4: Power & Energy Metrics
t4 = doc.add_table(rows=7, cols=5)
t4.alignment = WD_TABLE_ALIGNMENT.CENTER
t4_widths = [1.8, 1.1, 1.1, 1.1, 1.4]
style_table_header(t4.rows[0], t4_widths)
t4.rows[0].cells[0].paragraphs[0].text = "Power / Energy Metric"
t4.rows[0].cells[1].paragraphs[0].text = "Bulk 90nm"
t4.rows[0].cells[2].paragraphs[0].text = "SOI-BC"
t4.rows[0].cells[3].paragraphs[0].text = "SOI-FB"
t4.rows[0].cells[4].paragraphs[0].text = "Relative Advantage"

t4_rows = [
    ("Average Supply Current (Iavg)", "2.904 μA", "2.734 μA", "2.736 μA", "5.9% lower supply current"),
    ("Static Leakage Power (Vin=0V)", "1.37 pW", "72.3 pW", "70.5 pW", "Picowatt regime (<0.001% of Ptot)"),
    ("Static Leakage Power (Vin=1V)", "1.26 pW", "7.39 pW", "6.80 pW", "Picowatt regime"),
    ("Total Average Power (Pavg)", "2.904 μW", "2.734 μW", "2.736 μW", "5.9% reduction in total power"),
    ("Power-Delay Product (PDP)", "0.419 fJ", "0.181 fJ", "0.128 fJ", "56.8% to 69.5% energy reduction"),
    ("Energy-Delay Product (EDP)", "6.05e-26 J·s", "1.20e-26 J·s", "5.95e-27 J·s", "5.04x to 10.17x EDP improvement")
]

for idx, data in enumerate(t4_rows):
    row = t4.rows[idx+1]
    bg = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c_idx in range(5):
        row.cells[c_idx].paragraphs[0].text = data[c_idx]
    style_table_row(row, t4_widths, bg_hex=bg, text_alignments=[WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT])

doc.add_paragraph().paragraph_format.space_after = Pt(8)

if os.path.exists("plots/metrics_bar_chart.png"):
    doc.add_picture("plots/metrics_bar_chart.png", width=Inches(6.0))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 4: Side-by-side comparative bar chart summarizing primary metrics (Rise Time, Fall Time, Delay, Power, PDP, and EDP).")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

# ============================================================================
# Section 7: Load Capacitance Parametric Sweep (GUI View)
# ============================================================================
add_custom_heading("7. Load Capacitance Parametric Sensitivity Analysis", level=1)
p = doc.add_paragraph(
    "To evaluate how the delay advantage scales across differing circuit environments (from intrinsic-dominated local cell gates "
    "to extrinsic-dominated long interconnect buses), a parametric sweep was executed varying CL from 1.0 fF to 20.0 fF. "
    "Figure 5 displays the Parametric Sweep Tool capture."
)

if os.path.exists("plots_gui/gui_parametric_sweep.png"):
    doc.add_picture("plots_gui/gui_parametric_sweep.png", width=Inches(6.2))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 5: Parametric Sweep Tool GUI capture showing average delay tp vs. CL (left) and relative speedup factor (right).")
    r_cap.font.size = Pt(8.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_SECONDARY

# Table 5: CL Sweep Data
t5 = doc.add_table(rows=7, cols=5)
t5.alignment = WD_TABLE_ALIGNMENT.CENTER
t5_widths = [1.2, 1.3, 1.3, 1.3, 1.4]
style_table_header(t5.rows[0], t5_widths)
t5.rows[0].cells[0].paragraphs[0].text = "Load CL (fF)"
t5.rows[0].cells[1].paragraphs[0].text = "Bulk Delay (ps)"
t5.rows[0].cells[2].paragraphs[0].text = "SOI-BC Delay (ps)"
t5.rows[0].cells[3].paragraphs[0].text = "SOI-FB Delay (ps)"
t5.rows[0].cells[4].paragraphs[0].text = "Speedup Multiplier"

t5_rows = [
    ("1.0 fF", "51.60 ps", "22.07 ps", "16.05 ps", "2.34x (BC) / 3.21x (FB)"),
    ("2.0 fF", "74.94 ps", "33.35 ps", "23.84 ps", "2.25x (BC) / 3.14x (FB)"),
    ("5.0 fF", "144.36 ps", "66.32 ps", "46.64 ps", "2.18x (BC) / 3.10x (FB)"),
    ("10.0 fF", "259.71 ps", "120.85 ps", "84.38 ps", "2.15x (BC) / 3.08x (FB)"),
    ("15.0 fF", "371.72 ps", "175.29 ps", "122.09 ps", "2.12x (BC) / 3.04x (FB)"),
    ("20.0 fF", "461.86 ps", "229.68 ps", "159.83 ps", "2.01x (BC) / 2.89x (FB)")
]

for idx, data in enumerate(t5_rows):
    row = t5.rows[idx+1]
    bg = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c_idx in range(5):
        row.cells[c_idx].paragraphs[0].text = data[c_idx]
    style_table_row(row, t5_widths, bg_hex=bg, text_alignments=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER])

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# ============================================================================
# Section 8: Detailed Physical Interpretation & Device Physics
# ============================================================================
add_custom_heading("8. Detailed Physical Interpretation & Device Physics", level=1)
p = doc.add_paragraph(
    "8.1 Elimination of Junction Capacitance: In bulk silicon, drain diffusions form large-area p-n junctions with the substrate and wells. "
    "At sub-100 nm nodes, junction bottom capacitance (CJ) and perimeter sidewall capacitance (CJSW) account for 35% to 50% of the total inverter output node capacitance. "
    "In BSIM-SOI, the drain extends completely down to the 100 nm Buried Oxide (BOX) layer. The bottom plate capacitance is replaced by the dielectric capacitance "
    "across the BOX (Cbox = εox/Tbox ≈ 0.35 fF/μm²), which is approximately 3x smaller than a bulk silicon p-n depletion capacitance. "
    "Furthermore, lateral dielectric Shallow Trench Isolation (STI) eliminates sidewall junction capacitance completely (CJSW = 0). "
    "This cuts total switching capacitance by >30%, enabling the observed 2.18x speedup."
)
p = doc.add_paragraph(
    "8.2 Floating-Body Dynamic Overdrive (FB-SOI): In Partially Depleted SOI without a body tie, the neutral silicon body underneath the channel floats. "
    "During a low-to-high gate transition, capacitive gate-to-body coupling pulls the body potential positive (VBS > 0). "
    "By the MOS threshold voltage equation (Vth = Vth0 + γ[√(2φF - VBS) - √(2φF)]), a positive body potential dynamically lowers the threshold voltage during switching. "
    "This transient Vth reduction increases gate overdrive (VGS - Vth), boosting drain saturation current and discharging the load capacitance in just 46.6 ps."
)
p = doc.add_paragraph(
    "8.3 Body-Contacted Determinism (BC-SOI): While Floating-Body SOI delivers the lowest delay, it exhibits the 'history effect'—where delay varies depending on "
    "how recently the gate switched, caused by trapped impact-ionization charge in the floating body. "
    "In Body-Contacted SOI (BC-SOI), an ohmic body contact pins the body potential to GND (NMOS) and VDD (PMOS), eliminating history jitter and kink effects "
    "while still outperforming Bulk CMOS by more than 2x."
)
p = doc.add_paragraph(
    "8.4 Subthreshold Swing & Short-Channel Effects (SCE): In bulk CMOS, the deep depletion region capacitance degrades subthreshold swing to S ≈ 80–90 mV/dec. "
    "In thin-film SOI, channel depletion is vertically confined by the Buried Oxide, reducing depletion capacitance and improving subthreshold swing closer to "
    "the ideal room-temperature limit of 60 mV/dec. This enables sharper turn-off and superior resistance to Drain-Induced Barrier Lowering (DIBL)."
)

# ============================================================================
# Section 9: Cadence Virtuoso Cross-Tool Correlation Guide
# ============================================================================
add_custom_heading("9. Cadence Virtuoso vs. ngspice Cross-Tool Correlation Guide", level=1)
p = doc.add_paragraph(
    "When replicating this comparison in Cadence Virtuoso using the GPDK090 library: "
    "1. Open Virtuoso Schematic Editor and instantiate 'nmos' and 'pmos' from library 'gpdk090'. "
    "2. Set Length = 90 nm, NMOS Width = 180 nm, PMOS Width = 360 nm. "
    "3. Place 'vpulse' from 'analogLib' with V1=0V, V2=1.0V, tr=20ps, tf=20ps, period=2ns, and 'v_dc' with VDC=1.0V. "
    "4. Place 'cap' from 'analogLib' at output OUT with C = 5 fF. "
    "5. Launch ADE L, load Model Library 'gpdk090.scs' (section 'stat' / 'tt'), and configure Transient Analysis for 4.0 ns. "
    "6. In the ViVA Waveform Calculator, use: delay(?wf1 VT(\"/in\"), ?value1 0.5, ?edge1 \"rising\", ?wf2 VT(\"/out\"), ?value2 0.5, ?edge2 \"falling\") to extract tpHL. "
    "7. Compare the measured GPDK090 values directly against the BSIM-SOI values in Table 3."
)

# ============================================================================
# Section 10: Conclusion & Recommendations
# ============================================================================
add_custom_heading("10. Conclusion & Final Recommendations", level=1)
p = doc.add_paragraph(
    "1. BSIM-SOI technology delivers a decisive 2.18x speed improvement in deterministic Body-Contacted mode (tp = 66.3 ps) and a 3.10x speedup in Floating-Body mode (tp = 46.6 ps) "
    "over GPDK 90 nm Bulk CMOS (tp = 144.4 ps) under identical physical sizing (L=90nm, Wn=180nm, Wp=360nm, VDD=1.0V, CL=5fF).\n"
    "2. The performance advantage is driven primarily by the replacement of reverse-biased silicon p-n junction capacitances with dielectric Buried Oxide isolation (Cbox << Cj) and elimination of sidewall parasitics (Cjsw = 0).\n"
    "3. Power-Delay Product (PDP) is reduced by 56.8% to 69.5%, and Energy-Delay Product (EDP) is improved by 5.04x to 10.17x, confirming BSIM-SOI as an ideal architecture for high-speed, power-efficient nanoscale VLSI applications."
)

output_docx = "Comprehensive_Comparative_Analysis_90nm_Bulk_vs_BSIM_SOI_Kartheek.docx"
try:
    doc.save(output_docx)
    print(f"Report saved successfully as {output_docx}!")
except PermissionError:
    alt_name = "Comprehensive_Comparative_Analysis_90nm_Bulk_vs_BSIM_SOI_Kartheek_updated.docx"
    doc.save(alt_name)
    print(f"[NOTE] '{output_docx}' was open in Word. Saved as '{alt_name}' instead!")

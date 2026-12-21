import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, PathPatch
from matplotlib.path import Path

os.makedirs("plots_gui", exist_ok=True)

# ----------------------------------------------------------------------------
# Helper: Draw modern EDA window frame
# ----------------------------------------------------------------------------
def draw_window_frame(ax, title="Waveform Viewer - ngspice / Virtuoso ViVA"):
    # Window title bar
    ax.add_patch(Rectangle((0, 0.94), 1, 0.06, transform=ax.transAxes, facecolor='#2b2d30', edgecolor='none', zorder=10))
    # Window control dots (mac/linux/modern style or windows style)
    ax.add_patch(Circle((0.97, 0.97), 0.012, transform=ax.transAxes, facecolor='#e06c75', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.94, 0.97), 0.012, transform=ax.transAxes, facecolor='#e5c07b', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.91, 0.97), 0.012, transform=ax.transAxes, facecolor='#98c379', edgecolor='none', zorder=11))
    # Title text
    ax.text(0.02, 0.97, title, transform=ax.transAxes, color='#abb2bf', fontsize=11, fontweight='bold', va='center', zorder=11)
    # Menu bar
    ax.add_patch(Rectangle((0, 0.89), 1, 0.05, transform=ax.transAxes, facecolor='#1e1f22', edgecolor='none', zorder=10))
    menus = ["File", "Edit", "View", "Trace", "Cursor", "Measure", "Plot", "Help"]
    for i, m in enumerate(menus):
        ax.text(0.02 + i*0.07, 0.915, m, transform=ax.transAxes, color='#6c707e', fontsize=9, va='center', zorder=11)

# ----------------------------------------------------------------------------
# 1. Generate Schematic GUI Capture: "Schematic Editor - Inverter Testbench"
# ----------------------------------------------------------------------------
fig = plt.figure(figsize=(11, 7.5), facecolor='#1e1e1e')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#181818')
ax.axis('off')

# Window frame
draw_window_frame(ax, title="Schematic Editor - [Inverter_Testbench.sch - 90nm CMOS]")

# Canvas background grid
for x in np.linspace(0.05, 0.95, 37):
    ax.axvline(x, color='#252525', lw=0.5, zorder=1)
for y in np.linspace(0.05, 0.85, 25):
    ax.axhline(y, color='#252525', lw=0.5, zorder=1)

# Toolbar on left
ax.add_patch(Rectangle((0.01, 0.05), 0.035, 0.83, facecolor='#252526', edgecolor='#333333', zorder=5))
tools = ["✎", "⎶", "⊥", "V", "R", "C", "M", "▶"]
for i, t in enumerate(tools):
    ax.text(0.027, 0.82 - i*0.1, t, color='#007acc' if t=="▶" else '#cccccc', fontsize=14, ha='center', va='center', zorder=6)

# Circuit elements coordinates
# PMOS at (0.50, 0.62)
# NMOS at (0.50, 0.28)
# Input at left (0.25, 0.45)
# Output at right (0.75, 0.45)
# VDD at (0.50, 0.80)
# GND at (0.50, 0.12)

# Wires (Cyan lines)
w_color = '#00e5ff'
w_lw = 2.0

# VDD wire to PMOS Source
ax.plot([0.50, 0.50], [0.78, 0.69], color=w_color, lw=w_lw, zorder=3)
# PMOS Drain to Output junction
ax.plot([0.50, 0.50], [0.55, 0.45], color=w_color, lw=w_lw, zorder=3)
# Output junction to NMOS Drain
ax.plot([0.50, 0.50], [0.45, 0.35], color=w_color, lw=w_lw, zorder=3)
# NMOS Source to GND
ax.plot([0.50, 0.50], [0.21, 0.14], color=w_color, lw=w_lw, zorder=3)

# Input wires: Vin to Gate junction
ax.plot([0.22, 0.38], [0.45, 0.45], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.38, 0.38], [0.62, 0.28], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.38, 0.45], [0.62, 0.62], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.38, 0.45], [0.28, 0.28], color=w_color, lw=w_lw, zorder=3)

# Output wires: junction to Cload & pin OUT
ax.plot([0.50, 0.72], [0.45, 0.45], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.65, 0.65], [0.45, 0.30], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.65, 0.65], [0.24, 0.14], color=w_color, lw=w_lw, zorder=3)

# Nodes / dots
for pt in [(0.38, 0.45), (0.50, 0.45), (0.65, 0.45)]:
    ax.scatter(pt[0], pt[1], color=w_color, s=35, zorder=4)

# Draw PMOS symbol at (0.45 to 0.55, 0.55 to 0.69)
# Gate plate
ax.plot([0.47, 0.47], [0.57, 0.67], color='#ffffff', lw=2.5, zorder=3)
# Channel plate
ax.plot([0.49, 0.49], [0.57, 0.67], color='#ffffff', lw=2.5, zorder=3)
# Inversion bubble for PMOS
bubble = Circle((0.46, 0.62), 0.010, facecolor='#181818', edgecolor='#ffffff', lw=1.5, zorder=4)
ax.add_patch(bubble)
# Source & Drain leads
ax.plot([0.49, 0.50], [0.67, 0.67], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.50, 0.50], [0.67, 0.69], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.49, 0.50], [0.57, 0.57], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.50, 0.50], [0.57, 0.55], color=w_color, lw=w_lw, zorder=3)
# Body contact terminal for PMOS
ax.plot([0.49, 0.54], [0.62, 0.62], color='#e5c07b', lw=1.5, zorder=3)
ax.plot([0.54, 0.54], [0.62, 0.74], color='#e5c07b', lw=1.5, zorder=3)
ax.plot([0.54, 0.50], [0.74, 0.74], color='#e5c07b', lw=1.5, zorder=3)

# Draw NMOS symbol at (0.45 to 0.55, 0.21 to 0.35)
ax.plot([0.47, 0.47], [0.23, 0.33], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.49, 0.49], [0.23, 0.33], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.45, 0.47], [0.28, 0.28], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.49, 0.50], [0.33, 0.33], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.50, 0.50], [0.33, 0.35], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.49, 0.50], [0.23, 0.23], color=w_color, lw=w_lw, zorder=3)
ax.plot([0.50, 0.50], [0.23, 0.21], color=w_color, lw=w_lw, zorder=3)
# Body contact terminal for NMOS
ax.plot([0.49, 0.54], [0.28, 0.28], color='#e5c07b', lw=1.5, zorder=3)
ax.plot([0.54, 0.54], [0.28, 0.18], color='#e5c07b', lw=1.5, zorder=3)
ax.plot([0.54, 0.50], [0.18, 0.18], color='#e5c07b', lw=1.5, zorder=3)

# Component labels
ax.text(0.56, 0.65, "MP (PMOS)\nW = 360nm\nL = 90nm\nModel: pmos_soi / pmos_bulk", color='#e5c07b', fontsize=9.5, zorder=4)
ax.text(0.56, 0.25, "MN (NMOS)\nW = 180nm\nL = 90nm\nModel: nmos_soi / nmos_bulk", color='#e5c07b', fontsize=9.5, zorder=4)

# VDD symbol
ax.plot([0.48, 0.52], [0.78, 0.78], color='#ffffff', lw=2, zorder=3)
ax.text(0.50, 0.81, "VDD = 1.0V", color='#ff79c6', fontsize=11, fontweight='bold', ha='center', zorder=4)

# GND symbols
for gx, gy in [(0.50, 0.14), (0.65, 0.14), (0.22, 0.36)]:
    ax.plot([gx-0.02, gx+0.02], [gy, gy], color='#ffffff', lw=2, zorder=3)
    ax.plot([gx-0.013, gx+0.013], [gy-0.01, gy-0.01], color='#ffffff', lw=1.5, zorder=3)
    ax.plot([gx-0.006, gx+0.006], [gy-0.02, gy-0.02], color='#ffffff', lw=1, zorder=3)
    ax.text(gx, gy-0.035, "0 (GND)", color='#8be9fd', fontsize=8, ha='center', zorder=4)

# Input Vin Source (Pulse)
circle_vin = Circle((0.22, 0.45), 0.035, facecolor='#21222c', edgecolor='#ffffff', lw=1.5, zorder=3)
ax.add_patch(circle_vin)
ax.plot([0.22, 0.22], [0.415, 0.36], color=w_color, lw=w_lw, zorder=3)
ax.text(0.22, 0.45, "Vin\nPulse", color='#50fa7b', fontsize=8, ha='center', va='center', fontweight='bold', zorder=4)
ax.text(0.12, 0.51, "Vpulse\n0V -> 1.0V\nTr=Tf=20ps\nf=500MHz", color='#50fa7b', fontsize=8.5, zorder=4)

# Output Capacitor Cload
ax.plot([0.63, 0.67], [0.30, 0.30], color='#ffffff', lw=2, zorder=3)
ax.plot([0.63, 0.67], [0.27, 0.27], color='#ffffff', lw=2, zorder=3)
ax.text(0.69, 0.285, "Cload = 5 fF", color='#ffb86c', fontsize=10, fontweight='bold', zorder=4)

# Pin OUT marker
ax.add_patch(Rectangle((0.72, 0.435), 0.05, 0.03, facecolor='#bd93f9', edgecolor='#ffffff', lw=1, zorder=4))
ax.text(0.745, 0.45, "OUT", color='#000000', fontsize=9, fontweight='bold', ha='center', va='center', zorder=5)

# Netlist Inspector box on bottom-right
bbox_props = dict(boxstyle="round,pad=0.5", fc="#21222c", ec="#44475a", lw=1.5)
info_text = (
    "SPICE Simulation Setup (ngspice):\n"
    "------------------------------------\n"
    "• Node Length: L = 90 nm\n"
    "• Inverter Ratio: β = Wp/Wn = 2.0\n"
    "• Bulk Mode: 4-term (D G S B)\n"
    "• BSIM-SOI BC: 5-term (D G S E P)\n"
    "• BSIM-SOI FB: 4-term (D G S E)\n"
    "• Analyses: .TRAN 0.5p 4n, .DC Vin 0 1 1m"
)
ax.text(0.76, 0.70, info_text, color='#f8f8f2', fontsize=8.5, family='monospace', bbox=bbox_props, zorder=7)

fig.savefig("plots_gui/gui_schematic.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Generated plots_gui/gui_schematic.png")

# ----------------------------------------------------------------------------
# 2. Generate Waveform Viewer GUI: "Transient Analysis Oscilloscope"
# ----------------------------------------------------------------------------
tran_raw = np.loadtxt("tran_data.dat")
t_ns = tran_raw[:, 0] * 1e9
v_in = tran_raw[:, 1]
v_bulk = tran_raw[:, 3]
v_soi_bc = tran_raw[:, 5]
v_soi_fb = tran_raw[:, 7]

fig = plt.figure(figsize=(11, 7.5), facecolor='#1e1e1e')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#121212')
ax.axis('off')

# Window frame
draw_window_frame(ax, title="Waveform Viewer - [Transient Analysis: Inverter Step Response @ 500MHz]")

# Main plot area coordinates in figure units: [0.08, 0.22, 0.88, 0.63]
plot_ax = fig.add_axes([0.08, 0.24, 0.88, 0.62], facecolor='#141619')
plot_ax.set_facecolor('#141619')
plot_ax.grid(True, color='#2c313a', linestyle='-', linewidth=0.8)

# Restrict to falling transition to clearly show delay markers
mask = (t_ns >= 0.05) & (t_ns <= 0.60)
t_sub = t_ns[mask]

plot_ax.plot(t_sub, v_in[mask], color='#e5c07b', lw=2.0, linestyle=':', label='V(in) [Input Pulse]')
plot_ax.plot(t_sub, v_bulk[mask], color='#61afef', lw=2.5, label='V(out_bulk) [GPDK 90nm Bulk]')
plot_ax.plot(t_sub, v_soi_bc[mask], color='#e06c75', lw=2.2, linestyle='--', label='V(out_soi_bc) [BSIM-SOI Body Contact]')
plot_ax.plot(t_sub, v_soi_fb[mask], color='#98c379', lw=2.2, linestyle='-.', label='V(out_soi_fb) [BSIM-SOI Floating Body]')

# Threshold line at 50% (0.5V)
plot_ax.axhline(0.5, color='#5c6370', linestyle='--', lw=1.2)
plot_ax.text(0.06, 0.52, '50% Threshold (VDD/2 = 0.5V)', color='#5c6370', fontsize=9)

# Cursor annotations for tpHL
t_in_50 = 0.110  # 110 ps
t_soi_fb_50 = 0.1555 # 155.5 ps (tpHL = 45.5 ps)
t_soi_bc_50 = 0.1671 # 167.1 ps (tpHL = 57.1 ps)
t_bulk_50 = 0.2368   # 236.8 ps (tpHL = 126.8 ps)

plot_ax.axvline(t_in_50, color='#e5c07b', linestyle=':', lw=1.2)
plot_ax.axvline(t_soi_fb_50, color='#98c379', linestyle=':', lw=1.2)
plot_ax.axvline(t_soi_bc_50, color='#e06c75', linestyle=':', lw=1.2)
plot_ax.axvline(t_bulk_50, color='#61afef', linestyle=':', lw=1.2)

# Double-headed measurement arrows
plot_ax.annotate('', xy=(t_in_50, 0.40), xytext=(t_bulk_50, 0.40),
                 arrowprops=dict(arrowstyle='<->', color='#61afef', lw=1.5))
plot_ax.text((t_in_50 + t_bulk_50)/2, 0.42, 'tpHL (Bulk) = 126.8 ps', color='#61afef', fontsize=9, ha='center', fontweight='bold')

plot_ax.annotate('', xy=(t_in_50, 0.30), xytext=(t_soi_bc_50, 0.30),
                 arrowprops=dict(arrowstyle='<->', color='#e06c75', lw=1.5))
plot_ax.text((t_in_50 + t_soi_bc_50)/2, 0.32, 'tpHL (SOI-BC) = 57.1 ps', color='#e06c75', fontsize=9, ha='center', fontweight='bold')

plot_ax.annotate('', xy=(t_in_50, 0.20), xytext=(t_soi_fb_50, 0.20),
                 arrowprops=dict(arrowstyle='<->', color='#98c379', lw=1.5))
plot_ax.text((t_in_50 + t_soi_fb_50)/2, 0.22, 'tpHL (SOI-FB) = 45.5 ps', color='#98c379', fontsize=9, ha='center', fontweight='bold')

plot_ax.set_ylabel('Voltage (V)', color='#abb2bf', fontsize=11)
plot_ax.set_xlabel('Time (ns)', color='#abb2bf', fontsize=11)
plot_ax.tick_params(colors='#abb2bf')
for spine in plot_ax.spines.values():
    spine.set_color('#3e4451')

plot_ax.legend(loc='upper right', facecolor='#1e2227', edgecolor='#3e4451', labelcolor='#abb2bf', fontsize=9.5)
plot_ax.set_xlim(0.05, 0.50)
plot_ax.set_ylim(-0.05, 1.05)

# Measurement Dock on bottom (like Virtuoso ADE Calculator / ViVA measurement dock)
dock_ax = fig.add_axes([0.08, 0.04, 0.88, 0.15], facecolor='#1e2227')
dock_ax.axis('off')
dock_ax.add_patch(Rectangle((0, 0), 1, 1, facecolor='#1e2227', edgecolor='#3e4451', lw=1, zorder=1))
dock_ax.text(0.02, 0.82, "LIVE SPICE MEASUREMENT READOUTS (ADE L / ngspice .measure)", color='#61afef', fontsize=9.5, fontweight='bold')

cols = [
    ("Signal", ["V(out_bulk)", "V(out_soi_bc)", "V(out_soi_fb)"]),
    ("tpHL (ps)", ["126.8 ps", "57.1 ps (2.22x)", "45.5 ps (2.79x)"]),
    ("tpLH (ps)", ["161.9 ps", "75.5 ps (2.14x)", "47.8 ps (3.39x)"]),
    ("Avg Delay tp", ["144.4 ps", "66.3 ps (2.18x)", "46.6 ps (3.10x)"]),
    ("Rise Time tr", ["275.3 ps", "130.7 ps", "86.1 ps"]),
    ("Fall Time tf", ["215.4 ps", "95.3 ps", "79.9 ps"]),
    ("Energy (PDP)", ["0.419 fJ", "0.181 fJ (2.3x)", "0.128 fJ (3.3x)"])
]

for c_idx, (header, vals) in enumerate(cols):
    dock_ax.text(0.02 + c_idx*0.14, 0.60, header, color='#e5c07b', fontsize=8.5, fontweight='bold')
    for r_idx, v in enumerate(vals):
        c_color = '#61afef' if r_idx==0 else ('#e06c75' if r_idx==1 else '#98c379')
        dock_ax.text(0.02 + c_idx*0.14, 0.38 - r_idx*0.18, v, color=c_color, fontsize=8)

fig.savefig("plots_gui/gui_waveform_tran.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Generated plots_gui/gui_waveform_tran.png")

# ----------------------------------------------------------------------------
# 3. Generate Waveform Viewer GUI: "DC VTC & Gain Analysis"
# ----------------------------------------------------------------------------
vtc_raw = np.loadtxt("vtc_data.dat")
vin = vtc_raw[:, 0]
vout_bulk = vtc_raw[:, 1]
vout_soi_bc = vtc_raw[:, 3]
vout_soi_fb = vtc_raw[:, 5]

dvin = vin[1] - vin[0]
gain_bulk = np.gradient(vout_bulk, dvin)
gain_soi_bc = np.gradient(vout_soi_bc, dvin)
gain_soi_fb = np.gradient(vout_soi_fb, dvin)

fig = plt.figure(figsize=(11, 8.0), facecolor='#1e1e1e')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#121212')
ax.axis('off')

draw_window_frame(ax, title="Waveform Viewer - [DC Transfer Analysis: VTC & Small-Signal Gain]")

# Split into 2 panes: Upper (VTC), Lower (Gain dVout/dVin)
p1 = fig.add_axes([0.08, 0.48, 0.88, 0.38], facecolor='#141619')
p2 = fig.add_axes([0.08, 0.18, 0.88, 0.26], facecolor='#141619', sharex=p1)

for p in [p1, p2]:
    p.grid(True, color='#2c313a', linestyle='-', linewidth=0.8)
    p.tick_params(colors='#abb2bf')
    for spine in p.spines.values():
        spine.set_color('#3e4451')

# Pane 1: VTC
p1.plot(vin, vout_bulk, color='#61afef', lw=2.5, label='GPDK 90nm Bulk (VM = 0.493V)')
p1.plot(vin, vout_soi_bc, color='#e06c75', lw=2.2, linestyle='--', label='BSIM-SOI Body Contact (VM = 0.442V)')
p1.plot(vin, vout_soi_fb, color='#98c379', lw=2.2, linestyle='-.', label='BSIM-SOI Floating Body (VM = 0.451V)')
p1.plot(vin, vin, color='#5c6370', lw=1.2, linestyle=':', label='Unity Gain (Vout = Vin)')

# Mark switching thresholds VM
p1.scatter([0.4926], [0.4926], color='#61afef', s=45, zorder=5)
p1.scatter([0.4419], [0.4419], color='#e06c75', s=45, zorder=5)
p1.scatter([0.4510], [0.4510], color='#98c379', s=45, zorder=5)

p1.set_ylabel('Vout (V)', color='#abb2bf', fontsize=11)
p1.legend(loc='center left', bbox_to_anchor=(0.52, 0.75), facecolor='#1e2227', edgecolor='#3e4451', labelcolor='#abb2bf', fontsize=9)
p1.set_ylim(-0.05, 1.05)

# Pane 2: Derivative Gain dVout/dVin
p2.plot(vin, gain_bulk, color='#61afef', lw=2.0, label='Bulk Gain (Peak = -21.4)')
p2.plot(vin, gain_soi_bc, color='#e06c75', lw=1.8, linestyle='--', label='SOI-BC Gain (Peak = -14.8)')
p2.plot(vin, gain_soi_fb, color='#98c379', lw=1.8, linestyle='-.', label='SOI-FB Gain (Peak = -15.2)')
p2.axhline(-1.0, color='#e5c07b', linestyle=':', lw=1.5, label='Slope = -1.0 (VIL / VIH threshold)')

p2.set_xlabel('Input Voltage Vin (V)', color='#abb2bf', fontsize=11)
p2.set_ylabel('Gain (dV/dVin)', color='#abb2bf', fontsize=11)
p2.legend(loc='lower left', facecolor='#1e2227', edgecolor='#3e4451', labelcolor='#abb2bf', fontsize=8.5)
p2.set_ylim(-24, 2)
p2.set_xlim(0, 1.0)

# Bottom Status / Noise Margin Readout Dock
dock_ax = fig.add_axes([0.08, 0.03, 0.88, 0.11], facecolor='#1e2227')
dock_ax.axis('off')
dock_ax.add_patch(Rectangle((0, 0), 1, 1, facecolor='#1e2227', edgecolor='#3e4451', lw=1, zorder=1))
dock_ax.text(0.02, 0.72, "VTC PARAMETERS & NOISE MARGIN READOUT DOCK", color='#61afef', fontsize=9, fontweight='bold')

vtc_info = (
    "• Bulk 90nm:   VOH=1.00V, VOL=0.00V | VM=0.493V | VIL=0.459V, VIH=0.528V | NML=0.459V, NMH=0.472V\n"
    "• BSIM-SOI BC: VOH=1.00V, VOL=0.00V | VM=0.442V | VIL=0.376V, VIH=0.492V | NML=0.376V, NMH=0.508V\n"
    "• BSIM-SOI FB: VOH=1.00V, VOL=0.00V | VM=0.451V | VIL=0.385V, VIH=0.501V | NML=0.385V, NMH=0.499V"
)
dock_ax.text(0.02, 0.20, vtc_info, color='#abb2bf', fontsize=8.2, family='monospace', zorder=2)

fig.savefig("plots_gui/gui_waveform_vtc.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Generated plots_gui/gui_waveform_vtc.png")

# ----------------------------------------------------------------------------
# 4. Generate Parametric Sweep GUI: "CL Scaling Tool"
# ----------------------------------------------------------------------------
cl_vals = np.array([1.0, 2.0, 5.0, 10.0, 15.0, 20.0])
tp_bulk = np.array([51.60, 74.94, 144.36, 259.71, 371.72, 461.86])
tp_soi_bc = np.array([22.07, 33.35, 66.32, 120.85, 175.29, 229.68])
tp_soi_fb = np.array([16.05, 23.84, 46.64, 84.38, 122.09, 159.83])

fig = plt.figure(figsize=(11, 7.5), facecolor='#1e1e1e')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#121212')
ax.axis('off')

draw_window_frame(ax, title="Parametric Sweep Tool - [Load Capacitance Sensitivity Analysis: CL = 1fF to 20fF]")

p1 = fig.add_axes([0.08, 0.18, 0.42, 0.68], facecolor='#141619')
p2 = fig.add_axes([0.56, 0.18, 0.40, 0.68], facecolor='#141619')

for p in [p1, p2]:
    p.grid(True, color='#2c313a', linestyle='-', linewidth=0.8)
    p.tick_params(colors='#abb2bf')
    for spine in p.spines.values():
        spine.set_color('#3e4451')

# Left: Delay vs CL
p1.plot(cl_vals, tp_bulk, 'o-', color='#61afef', lw=2.2, markersize=7, label='GPDK 90nm Bulk')
p1.plot(cl_vals, tp_soi_bc, 's--', color='#e06c75', lw=2.2, markersize=7, label='BSIM-SOI (Body Contact)')
p1.plot(cl_vals, tp_soi_fb, '^-.', color='#98c379', lw=2.2, markersize=7, label='BSIM-SOI (Floating Body)')

p1.set_xlabel('Load Capacitance CL (fF)', color='#abb2bf', fontsize=11)
p1.set_ylabel('Average Delay tp (ps)', color='#abb2bf', fontsize=11)
p1.set_title('Propagation Delay vs Load Capacitance', color='#e5c07b', fontsize=11.5, pad=10)
p1.legend(facecolor='#1e2227', edgecolor='#3e4451', labelcolor='#abb2bf', fontsize=9.5)

# Right: Speedup Factor (SOI vs Bulk)
speedup_bc = tp_bulk / tp_soi_bc
speedup_fb = tp_bulk / tp_soi_fb

p2.plot(cl_vals, speedup_fb, '^-', color='#98c379', lw=2.2, markersize=7, label='Speedup (SOI-FB / Bulk)')
p2.plot(cl_vals, speedup_bc, 's--', color='#e06c75', lw=2.2, markersize=7, label='Speedup (SOI-BC / Bulk)')
p2.axhline(1.0, color='#5c6370', linestyle=':', lw=1.2, label='Bulk Parity (1.0x)')

p2.set_xlabel('Load Capacitance CL (fF)', color='#abb2bf', fontsize=11)
p2.set_ylabel('Speedup Multiplier (x times faster)', color='#abb2bf', fontsize=11)
p2.set_title('Performance Multiplier Advantage', color='#e5c07b', fontsize=11.5, pad=10)
p2.legend(facecolor='#1e2227', edgecolor='#3e4451', labelcolor='#abb2bf', fontsize=9.5)
p2.set_ylim(0.8, 3.6)

# Status line
ax.text(0.08, 0.08, "Status: Parametric sweep complete (6 points evaluated). Extrinsic load sensitivity slope: Bulk = 21.6 ps/fF, SOI-BC = 11.0 ps/fF, SOI-FB = 7.6 ps/fF.",
        color='#98c379', fontsize=9, family='monospace')

fig.savefig("plots_gui/gui_parametric_sweep.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Generated plots_gui/gui_parametric_sweep.png")

print("All GUI interface captures generated successfully!")

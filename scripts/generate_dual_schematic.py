import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

os.makedirs("plots_gui", exist_ok=True)

fig = plt.figure(figsize=(13, 8.2), facecolor='#1e1e1e')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#181818')
ax.axis('off')

# Window frame
ax.add_patch(Rectangle((0, 0.94), 1, 0.06, facecolor='#2b2d30', edgecolor='none', zorder=10))
ax.add_patch(Circle((0.97, 0.97), 0.010, facecolor='#e06c75', edgecolor='none', zorder=11))
ax.add_patch(Circle((0.945, 0.97), 0.010, facecolor='#e5c07b', edgecolor='none', zorder=11))
ax.add_patch(Circle((0.92, 0.97), 0.010, facecolor='#98c379', edgecolor='none', zorder=11))
ax.text(0.02, 0.97, "Schematic Editor - [Dual_Inverter_Comparison_Testbench.sch: Bulk 90nm vs. BSIM-SOI 90nm]", 
        color='#abb2bf', fontsize=11, fontweight='bold', va='center', zorder=11)

# Menu bar
ax.add_patch(Rectangle((0, 0.89), 1, 0.05, facecolor='#1e1f22', edgecolor='none', zorder=10))
menus = ["File", "Edit", "View", "Add", "Wire", "Simulate", "Tools", "Help"]
for i, m in enumerate(menus):
    ax.text(0.02 + i*0.065, 0.915, m, color='#6c707e', fontsize=9, va='center', zorder=11)

# Canvas grid
for x in np.linspace(0.05, 0.95, 45):
    ax.axvline(x, color='#242526', lw=0.5, zorder=1)
for y in np.linspace(0.05, 0.85, 30):
    ax.axhline(y, color='#242526', lw=0.5, zorder=1)

# Toolbar on left
ax.add_patch(Rectangle((0.01, 0.05), 0.030, 0.83, facecolor='#252526', edgecolor='#333333', zorder=5))
tools = ["✎", "⎶", "⊥", "V", "R", "C", "M", "▶"]
for i, t in enumerate(tools):
    ax.text(0.025, 0.82 - i*0.1, t, color='#007acc' if t=="▶" else '#cccccc', fontsize=13, ha='center', va='center', zorder=6)

# Colors
w_col = '#00e5ff'   # Wires
b_col = '#e5c07b'   # Body/Substrate
p_col = '#ff79c6'   # VDD
g_col = '#8be9fd'   # GND

# ============================================================================
# Central Input Source Vin (feeds both inverters)
# ============================================================================
circle_vin = Circle((0.12, 0.47), 0.035, facecolor='#21222c', edgecolor='#ffffff', lw=1.5, zorder=3)
ax.add_patch(circle_vin)
ax.plot([0.12, 0.12], [0.435, 0.38], color=w_col, lw=2, zorder=3)
# GND for Vin
ax.plot([0.105, 0.135], [0.38, 0.38], color='#ffffff', lw=2, zorder=3)
ax.plot([0.11, 0.13], [0.37, 0.37], color='#ffffff', lw=1.5, zorder=3)
ax.plot([0.115, 0.125], [0.36, 0.36], color='#ffffff', lw=1, zorder=3)

ax.text(0.12, 0.47, "Vin\nPulse", color='#50fa7b', fontsize=8, ha='center', va='center', fontweight='bold', zorder=4)
ax.text(0.05, 0.53, "Common Input\n0V -> 1.0V\nTr=Tf=20ps\nf=500MHz", color='#50fa7b', fontsize=8.5, zorder=4)

# Common Vin Bus Wire
ax.plot([0.155, 0.20], [0.47, 0.47], color=w_col, lw=2, zorder=3)
ax.plot([0.20, 0.20], [0.65, 0.29], color=w_col, lw=2, zorder=3)

# Wire feeding Inverter 1 (Bulk)
ax.plot([0.20, 0.32], [0.65, 0.65], color=w_col, lw=2, zorder=3)
ax.plot([0.20, 0.32], [0.29, 0.29], color=w_col, lw=2, zorder=3)

# Wire feeding Inverter 2 (SOI)
ax.plot([0.20, 0.20], [0.75, 0.75], color=w_col, lw=2, zorder=3)
ax.plot([0.20, 0.68], [0.75, 0.75], color=w_col, lw=2, zorder=3)
ax.plot([0.68, 0.68], [0.65, 0.29], color=w_col, lw=2, zorder=3)
ax.plot([0.68, 0.72], [0.65, 0.65], color=w_col, lw=2, zorder=3)
ax.plot([0.68, 0.72], [0.29, 0.29], color=w_col, lw=2, zorder=3)

ax.scatter([0.20, 0.20, 0.68, 0.68], [0.65, 0.29, 0.65, 0.29], color=w_col, s=30, zorder=5)

# ============================================================================
# INVERTER 1: GPDK 90nm Bulk CMOS (Left Block: x ~ 0.26 to 0.52)
# ============================================================================
ax.add_patch(Rectangle((0.26, 0.08), 0.28, 0.75, facecolor='#1a1f26', edgecolor='#61afef', lw=1.5, linestyle='--', zorder=2))
ax.text(0.40, 0.80, "CASE 1: GPDK 90nm Bulk CMOS", color='#61afef', fontsize=11, fontweight='bold', ha='center', zorder=4)

# VDD Bulk
ax.plot([0.40, 0.40], [0.75, 0.70], color=w_col, lw=2, zorder=3)
ax.plot([0.38, 0.42], [0.75, 0.75], color='#ffffff', lw=2, zorder=3)
ax.text(0.40, 0.77, "VDD = 1.0V", color=p_col, fontsize=9.5, fontweight='bold', ha='center', zorder=4)

# PMOS Bulk (0.35 to 0.45, 0.58 to 0.70)
ax.plot([0.35, 0.35], [0.60, 0.70], color='#ffffff', lw=2.5, zorder=3) # Gate plate
ax.plot([0.37, 0.37], [0.60, 0.70], color='#ffffff', lw=2.5, zorder=3) # Channel plate
ax.add_patch(Circle((0.34, 0.65), 0.010, facecolor='#181818', edgecolor='#ffffff', lw=1.5, zorder=4))
ax.plot([0.32, 0.33], [0.65, 0.65], color=w_col, lw=2, zorder=3)
# Source & Drain
ax.plot([0.37, 0.40], [0.70, 0.70], color=w_col, lw=2, zorder=3) # Source lead
ax.plot([0.37, 0.40], [0.60, 0.60], color=w_col, lw=2, zorder=3) # Drain lead
ax.plot([0.40, 0.40], [0.60, 0.47], color=w_col, lw=2, zorder=3) # Drain to Out
# Bulk contact (N-Well tied to VDD)
ax.plot([0.37, 0.43], [0.65, 0.65], color=b_col, lw=1.5, zorder=3)
ax.plot([0.43, 0.43], [0.65, 0.73], color=b_col, lw=1.5, zorder=3)
ax.plot([0.43, 0.40], [0.73, 0.73], color=b_col, lw=1.5, zorder=3)
ax.text(0.44, 0.65, "Bulk: N-Well\ntied to VDD", color=b_col, fontsize=7.5, zorder=4)

# NMOS Bulk (0.35 to 0.45, 0.24 to 0.36)
ax.plot([0.35, 0.35], [0.24, 0.34], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.37, 0.37], [0.24, 0.34], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.32, 0.35], [0.29, 0.29], color=w_col, lw=2, zorder=3)
# Source & Drain
ax.plot([0.37, 0.40], [0.34, 0.34], color=w_col, lw=2, zorder=3) # Drain lead
ax.plot([0.40, 0.40], [0.34, 0.47], color=w_col, lw=2, zorder=3) # Drain to Out
ax.plot([0.37, 0.40], [0.24, 0.24], color=w_col, lw=2, zorder=3) # Source lead
ax.plot([0.40, 0.40], [0.24, 0.17], color=w_col, lw=2, zorder=3) # Source to GND
# Bulk contact (P-Substrate tied to GND)
ax.plot([0.37, 0.43], [0.29, 0.29], color=b_col, lw=1.5, zorder=3)
ax.plot([0.43, 0.43], [0.29, 0.20], color=b_col, lw=1.5, zorder=3)
ax.plot([0.43, 0.40], [0.20, 0.20], color=b_col, lw=1.5, zorder=3)
ax.text(0.44, 0.29, "Bulk: P-Sub\ntied to GND", color=b_col, fontsize=7.5, zorder=4)

# GND Bulk
ax.plot([0.38, 0.42], [0.17, 0.17], color='#ffffff', lw=2, zorder=3)
ax.plot([0.385, 0.415], [0.16, 0.16], color='#ffffff', lw=1.5, zorder=3)
ax.plot([0.39, 0.41], [0.15, 0.15], color='#ffffff', lw=1, zorder=3)
ax.text(0.40, 0.125, "0 (GND)", color=g_col, fontsize=8, ha='center', zorder=4)

# Bulk Output wire & Capacitor
ax.plot([0.40, 0.50], [0.47, 0.47], color=w_col, lw=2, zorder=3)
ax.scatter([0.40, 0.46], [0.47, 0.47], color=w_col, s=30, zorder=5)
# Cload Bulk
ax.plot([0.46, 0.46], [0.47, 0.35], color=w_col, lw=2, zorder=3)
ax.plot([0.44, 0.48], [0.35, 0.35], color='#ffffff', lw=2, zorder=3)
ax.plot([0.44, 0.48], [0.33, 0.33], color='#ffffff', lw=2, zorder=3)
ax.plot([0.46, 0.46], [0.33, 0.24], color=w_col, lw=2, zorder=3)
# GND for CL1
ax.plot([0.45, 0.47], [0.24, 0.24], color='#ffffff', lw=1.5, zorder=3)
ax.plot([0.455, 0.465], [0.23, 0.23], color='#ffffff', lw=1, zorder=3)
ax.text(0.48, 0.34, "CL1=5fF", color='#ffb86c', fontsize=8, zorder=4)

# OUT pin Bulk
ax.add_patch(Rectangle((0.49, 0.455), 0.045, 0.03, facecolor='#61afef', edgecolor='#ffffff', lw=1, zorder=4))
ax.text(0.512, 0.47, "OUT_B", color='#000000', fontsize=8, fontweight='bold', ha='center', va='center', zorder=5)

# Parasitic Callout Bulk
ax.text(0.27, 0.10, "Parasitics: Large p-n Junction\nCapacitance Cj + Cjsw (~3.2 fF)", color='#e06c75', fontsize=8, zorder=4)

# ============================================================================
# INVERTER 2: 90nm BSIM-SOI (Right Block: x ~ 0.58 to 0.94)
# ============================================================================
ax.add_patch(Rectangle((0.58, 0.08), 0.37, 0.75, facecolor='#1f1c24', edgecolor='#e06c75', lw=1.5, linestyle='--', zorder=2))
ax.text(0.76, 0.80, "CASE 2: 90nm BSIM-SOI (Silicon-On-Insulator)", color='#e06c75', fontsize=11, fontweight='bold', ha='center', zorder=4)

# VDD SOI
ax.plot([0.76, 0.76], [0.75, 0.70], color=w_col, lw=2, zorder=3)
ax.plot([0.74, 0.78], [0.75, 0.75], color='#ffffff', lw=2, zorder=3)
ax.text(0.76, 0.77, "VDD = 1.0V", color=p_col, fontsize=9.5, fontweight='bold', ha='center', zorder=4)

# PMOS SOI (0.71 to 0.81, 0.58 to 0.70)
ax.plot([0.72, 0.72], [0.60, 0.70], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.74, 0.74], [0.60, 0.70], color='#ffffff', lw=2.5, zorder=3)
ax.add_patch(Circle((0.71, 0.65), 0.010, facecolor='#181818', edgecolor='#ffffff', lw=1.5, zorder=4))
ax.plot([0.68, 0.70], [0.65, 0.65], color=w_col, lw=2, zorder=3)
# Source & Drain
ax.plot([0.74, 0.76], [0.70, 0.70], color=w_col, lw=2, zorder=3)
ax.plot([0.74, 0.76], [0.60, 0.60], color=w_col, lw=2, zorder=3)
ax.plot([0.76, 0.76], [0.60, 0.47], color=w_col, lw=2, zorder=3)
# SOI BOX & Substrate/Body terminals
ax.plot([0.74, 0.79], [0.65, 0.65], color='#98c379', lw=1.5, zorder=3) # Body terminal P
ax.plot([0.79, 0.79], [0.65, 0.73], color='#98c379', lw=1.5, zorder=3)
ax.plot([0.79, 0.76], [0.73, 0.73], color='#98c379', lw=1.5, zorder=3)
ax.text(0.80, 0.65, "Body P: tied VDD (BC)\nor Floating (FB)", color='#98c379', fontsize=7.5, zorder=4)

# NMOS SOI (0.71 to 0.81, 0.24 to 0.36)
ax.plot([0.72, 0.72], [0.24, 0.34], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.74, 0.74], [0.24, 0.34], color='#ffffff', lw=2.5, zorder=3)
ax.plot([0.68, 0.72], [0.29, 0.29], color=w_col, lw=2, zorder=3)
# Source & Drain
ax.plot([0.74, 0.76], [0.34, 0.34], color=w_col, lw=2, zorder=3)
ax.plot([0.76, 0.76], [0.34, 0.47], color=w_col, lw=2, zorder=3)
ax.plot([0.74, 0.76], [0.24, 0.24], color=w_col, lw=2, zorder=3)
ax.plot([0.76, 0.76], [0.24, 0.17], color=w_col, lw=2, zorder=3)
# SOI Body terminal P tied GND
ax.plot([0.74, 0.79], [0.29, 0.29], color='#98c379', lw=1.5, zorder=3)
ax.plot([0.79, 0.79], [0.29, 0.20], color='#98c379', lw=1.5, zorder=3)
ax.plot([0.79, 0.76], [0.20, 0.20], color='#98c379', lw=1.5, zorder=3)
ax.text(0.80, 0.29, "Body P: tied GND (BC)\nBack-Gate E: tied GND", color='#98c379', fontsize=7.5, zorder=4)

# GND SOI
ax.plot([0.74, 0.78], [0.17, 0.17], color='#ffffff', lw=2, zorder=3)
ax.plot([0.745, 0.775], [0.16, 0.16], color='#ffffff', lw=1.5, zorder=3)
ax.plot([0.75, 0.77], [0.15, 0.15], color='#ffffff', lw=1, zorder=3)
ax.text(0.76, 0.125, "0 (GND)", color=g_col, fontsize=8, ha='center', zorder=4)

# SOI Output wire & Capacitor
ax.plot([0.76, 0.86], [0.47, 0.47], color=w_col, lw=2, zorder=3)
ax.scatter([0.76, 0.82], [0.47, 0.47], color=w_col, s=30, zorder=5)
# Cload SOI
ax.plot([0.82, 0.82], [0.47, 0.35], color=w_col, lw=2, zorder=3)
ax.plot([0.80, 0.84], [0.35, 0.35], color='#ffffff', lw=2, zorder=3)
ax.plot([0.80, 0.84], [0.33, 0.33], color='#ffffff', lw=2, zorder=3)
ax.plot([0.82, 0.82], [0.33, 0.24], color=w_col, lw=2, zorder=3)
# GND for CL2
ax.plot([0.81, 0.83], [0.24, 0.24], color='#ffffff', lw=1.5, zorder=3)
ax.plot([0.815, 0.825], [0.23, 0.23], color='#ffffff', lw=1, zorder=3)
ax.text(0.84, 0.34, "CL2=5fF", color='#ffb86c', fontsize=8, zorder=4)

# OUT pin SOI
ax.add_patch(Rectangle((0.85, 0.455), 0.05, 0.03, facecolor='#e06c75', edgecolor='#ffffff', lw=1, zorder=4))
ax.text(0.875, 0.47, "OUT_SOI", color='#000000', fontsize=8, fontweight='bold', ha='center', va='center', zorder=5)

# Buried Oxide Callout SOI
ax.text(0.59, 0.10, "Dielectric Isolation: 100nm BOX Layer\nCbox = 0.35 fF/μm² (3x lower), Cjsw = 0\nDelay cut from 144 ps to 66 ps (2.18x)!", 
        color='#98c379', fontsize=8, fontweight='bold', zorder=4)

fig.savefig("plots_gui/gui_schematic.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Regenerated dual inverter schematic in plots_gui/gui_schematic.png")

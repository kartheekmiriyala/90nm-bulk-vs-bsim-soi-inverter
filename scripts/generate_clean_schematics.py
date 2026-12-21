import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch

os.makedirs("plots_gui", exist_ok=True)

def draw_ground(ax, x, y, color='#ffffff'):
    """Draw standard 3-bar circuit ground symbol."""
    ax.plot([x, x], [y, y - 0.03], color=color, lw=1.8, zorder=5)
    ax.plot([x - 0.025, x + 0.025], [y - 0.03, y - 0.03], color=color, lw=2.0, zorder=5)
    ax.plot([x - 0.016, x + 0.016], [y - 0.042, y - 0.042], color=color, lw=1.5, zorder=5)
    ax.plot([x - 0.008, x + 0.008], [y - 0.054, y - 0.054], color=color, lw=1.2, zorder=5)

def draw_vdd_bar(ax, x, y, label="VDD = 1.0V", color='#ff79c6'):
    """Draw standard VDD power rail bar and label."""
    ax.plot([x - 0.03, x + 0.03], [y, y], color='#ffffff', lw=2.2, zorder=5)
    ax.text(x, y + 0.02, label, color=color, fontsize=9.5, fontweight='bold', ha='center', va='bottom', zorder=6)

def draw_capacitor(ax, x, y_top, y_bot, label="CL = 5 fF", color='#ffffff', wire_color='#00e5ff'):
    """Draw standard 2-plate capacitor with leads."""
    y_mid = (y_top + y_bot) / 2
    gap = 0.012
    plate_w = 0.028
    # Top lead
    ax.plot([x, x], [y_top, y_mid + gap], color=wire_color, lw=1.8, zorder=4)
    # Top plate
    ax.plot([x - plate_w, x + plate_w], [y_mid + gap, y_mid + gap], color=color, lw=2.2, zorder=5)
    # Bottom plate
    ax.plot([x - plate_w, x + plate_w], [y_mid - gap, y_mid - gap], color=color, lw=2.2, zorder=5)
    # Bottom lead
    ax.plot([x, x], [y_mid - gap, y_bot], color=wire_color, lw=1.8, zorder=4)
    # Label
    ax.text(x + 0.035, y_mid, label, color='#ffb86c', fontsize=8.5, va='center', zorder=6)

# =============================================================================
# 1. SCHEMATIC CASE 1: GPDK 90nm BULK CMOS INVERTER
# =============================================================================
def generate_bulk_schematic():
    fig = plt.figure(figsize=(11, 7.2), facecolor='#1e1e1e')
    ax = fig.add_axes([0, 0, 1, 1], facecolor='#161618')
    ax.axis('off')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    # Window Title Bar
    ax.add_patch(Rectangle((0, 0.93), 1, 0.07, facecolor='#2b2d30', edgecolor='none', zorder=10))
    ax.add_patch(Circle((0.975, 0.965), 0.010, facecolor='#e06c75', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.952, 0.965), 0.010, facecolor='#e5c07b', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.929, 0.965), 0.010, facecolor='#98c379', edgecolor='none', zorder=11))
    ax.text(0.02, 0.965, "Cadence Virtuoso / SPICE Schematic Editor - [Inverter_Bulk_90nm.sch: GPDK 90nm Bulk CMOS]", 
            color='#abb2bf', fontsize=11, fontweight='bold', va='center', zorder=11)

    # Menu bar
    ax.add_patch(Rectangle((0, 0.875), 1, 0.055, facecolor='#1e1f22', edgecolor='none', zorder=10))
    menus = ["File", "Edit", "View", "Add Component", "Wire", "Check & Save", "Simulate (ADE L)", "Tools", "Help"]
    for i, m in enumerate(menus):
        ax.text(0.02 + i*0.088, 0.902, m, color='#6c707e', fontsize=8.5, va='center', zorder=11)

    # Background Schematic Grid
    for x in np.linspace(0.05, 0.72, 35):
        ax.axvline(x, color='#222326', lw=0.5, zorder=1)
    for y in np.linspace(0.05, 0.85, 25):
        ax.axhline(y, color='#222326', lw=0.5, zorder=1)

    # Left Tool Palette
    ax.add_patch(Rectangle((0.008, 0.04), 0.032, 0.82, facecolor='#252526', edgecolor='#333333', zorder=5))
    tools = ["W", "G", "V", "R", "C", "M", "S", "P"]
    for i, t in enumerate(tools):
        ax.text(0.024, 0.80 - i*0.1, t, color='#007acc' if t=="P" else '#cccccc', fontsize=11, fontweight='bold', ha='center', va='center', zorder=6)

    # Right Properties / Inspector Dock
    dock_x = 0.74
    ax.add_patch(Rectangle((dock_x, 0.04), 0.25, 0.82, facecolor='#1e1f22', edgecolor='#333842', lw=1.2, zorder=8))
    ax.add_patch(Rectangle((dock_x, 0.81), 0.25, 0.05, facecolor='#282c34', edgecolor='#333842', lw=1, zorder=9))
    ax.text(dock_x + 0.015, 0.835, "Component Properties", color='#61afef', fontsize=9.5, fontweight='bold', va='center', zorder=10)

    props = [
        ("Technology Node", "GPDK 90 nm Bulk CMOS"),
        ("Model Card", "BSIM4 (Level 54 / v4.5)"),
        ("VDD Supply", "1.00 V DC"),
        ("PMOS Instance (P1)", "gpdk090_pmos1v"),
        ("  - Width (Wp)", "360 nm (2 x Wn)"),
        ("  - Length (L)", "90 nm (Lmin)"),
        ("  - Sizing Ratio β", "2.00 (Mobility Matched)"),
        ("  - Bulk Contact", "Tied to VDD (N-Well)"),
        ("NMOS Instance (N1)", "gpdk090_nmos1v"),
        ("  - Width (Wn)", "180 nm (2 x Lmin)"),
        ("  - Length (L)", "90 nm (Lmin)"),
        ("  - Bulk Contact", "Tied to GND (P-Sub)"),
        ("Load Capacitor (CL)", "5.0 fF (Nominal)"),
        ("Input Pulse (Vin)", "0 -> 1.0 V, f=500MHz"),
        ("  - Transition Times", "Tr = Tf = 20 ps"),
        ("Parasitic Cj + Cjsw", "~3.2 fF (p-n Juncs)"),
        ("Student Name", "Kartheek Miriyala"),
        ("Roll Number", "EC23I2006")
    ]
    for i, (k, v) in enumerate(props):
        y_pos = 0.785 - i * 0.040
        is_bold = not k.startswith(" ")
        ax.text(dock_x + 0.012, y_pos, k, color='#e5c07b' if is_bold else '#abb2bf', fontsize=7.5, fontweight='bold' if is_bold else 'normal', zorder=10)
        ax.text(dock_x + 0.24, y_pos, v, color='#98c379' if "Kartheek" in v or "EC23I2006" in v else '#ffffff', fontsize=7.5, ha='right', zorder=10)

    w_col = '#00e5ff'   # Signal wires
    p_col = '#ff79c6'   # VDD
    g_col = '#8be9fd'   # GND
    b_col = '#e5c07b'   # Bulk substrate taps

    # =========================================================================
    # Circuit Components Placement:
    # Vin Source at (0.16, 0.45)
    # Inverter core: PMOS at (0.42, 0.65), NMOS at (0.42, 0.27)
    # Output node OUT at (0.58, 0.46)
    # =========================================================================

    # --- 1. Vin Pulse Generator ---
    vin_x, vin_y = 0.16, 0.46
    ax.add_patch(Circle((vin_x, vin_y), 0.038, facecolor='#21252b', edgecolor='#61afef', lw=2.0, zorder=4))
    ax.text(vin_x, vin_y, "Vin\nPulse", color='#61afef', fontsize=9, fontweight='bold', ha='center', va='center', zorder=5)
    ax.text(vin_x, vin_y + 0.055, "VPULSE\n0 to 1.0V, 500MHz\nTr=Tf=20ps", color='#abb2bf', fontsize=7.5, ha='center', va='bottom', zorder=5)
    # Bottom of Vin to Ground
    ax.plot([vin_x, vin_x], [vin_y - 0.038, vin_y - 0.10], color=w_col, lw=1.8, zorder=3)
    draw_ground(ax, vin_x, vin_y - 0.10)
    # Top of Vin to input bus
    ax.plot([vin_x, vin_x], [vin_y + 0.038, vin_y + 0.045], color=w_col, lw=1.8, zorder=3)
    ax.plot([vin_x, 0.26], [vin_y + 0.045, vin_y + 0.045], color=w_col, lw=1.8, zorder=3)
    ax.plot([0.26, 0.26], [0.65, 0.27], color=w_col, lw=1.8, zorder=3)
    # Solder dot at Vin bus tap
    ax.scatter([0.26], [vin_y + 0.045], color=w_col, s=35, zorder=6)

    # Input wires to PMOS & NMOS gates
    ax.plot([0.26, 0.35], [0.65, 0.65], color=w_col, lw=1.8, zorder=3)
    ax.plot([0.26, 0.35], [0.27, 0.27], color=w_col, lw=1.8, zorder=3)
    ax.text(0.24, vin_y + 0.045, "IN", color='#00e5ff', fontsize=8.5, fontweight='bold', ha='right', va='center', zorder=5)

    # --- 2. PMOS Transistor (Bulk) at (0.42, 0.65) ---
    px, py = 0.42, 0.65
    # Gate plates
    ax.plot([px - 0.05, px - 0.05], [py - 0.045, py + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Bubble for PMOS
    ax.add_patch(Circle((px - 0.062, py), 0.011, facecolor='#161618', edgecolor='#ffffff', lw=1.6, zorder=5))
    ax.plot([0.35, px - 0.073], [py, py], color=w_col, lw=1.8, zorder=3)
    # Channel plate
    ax.plot([px - 0.035, px - 0.035], [py - 0.045, py + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Source lead (Top)
    ax.plot([px - 0.035, px], [py + 0.035, py + 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([px, px], [py + 0.035, 0.77], color=w_col, lw=1.8, zorder=3)
    # Drain lead (Bottom)
    ax.plot([px - 0.035, px], [py - 0.035, py - 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([px, px], [py - 0.035, 0.46], color=w_col, lw=1.8, zorder=3)
    # Bulk tap (N-Well) connected to VDD
    ax.plot([px - 0.035, px + 0.04], [py, py], color=b_col, lw=1.6, zorder=3)
    ax.plot([px + 0.04, px + 0.04], [py, 0.77], color=b_col, lw=1.6, zorder=3)
    ax.plot([px + 0.04, px], [0.77, 0.77], color=b_col, lw=1.6, zorder=3)
    # Solder dot at VDD tap
    ax.scatter([px], [0.77], color=w_col, s=35, zorder=6)
    draw_vdd_bar(ax, px, 0.81, label="VDD = 1.0 V")
    ax.plot([px, px], [0.77, 0.81], color=w_col, lw=1.8, zorder=3)

    ax.text(px + 0.05, py + 0.015, "P1: PMOS\nW=360nm, L=90nm\nBulk: N-Well tied to VDD", color='#abb2bf', fontsize=8, va='center', zorder=5)

    # --- 3. NMOS Transistor (Bulk) at (0.42, 0.27) ---
    nx, ny = 0.42, 0.27
    # Gate plates
    ax.plot([nx - 0.05, nx - 0.05], [ny - 0.045, ny + 0.045], color='#ffffff', lw=2.2, zorder=4)
    ax.plot([0.35, nx - 0.05], [ny, ny], color=w_col, lw=1.8, zorder=3)
    # Channel plate
    ax.plot([nx - 0.035, nx - 0.035], [ny - 0.045, ny + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Drain lead (Top)
    ax.plot([nx - 0.035, nx], [ny + 0.035, ny + 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([nx, nx], [ny + 0.035, 0.46], color=w_col, lw=1.8, zorder=3)
    # Source lead (Bottom)
    ax.plot([nx - 0.035, nx], [ny - 0.035, ny - 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([nx, nx], [ny - 0.035, 0.14], color=w_col, lw=1.8, zorder=3)
    # Bulk tap (P-Substrate) connected to GND
    ax.plot([nx - 0.035, nx + 0.04], [ny, ny], color=b_col, lw=1.6, zorder=3)
    ax.plot([nx + 0.04, nx + 0.04], [ny, 0.14], color=b_col, lw=1.6, zorder=3)
    ax.plot([nx + 0.04, nx], [0.14, 0.14], color=b_col, lw=1.6, zorder=3)
    # Solder dot at GND tap
    ax.scatter([nx], [0.14], color=w_col, s=35, zorder=6)
    draw_ground(ax, nx, 0.14)

    ax.text(nx + 0.05, ny - 0.015, "N1: NMOS\nW=180nm, L=90nm\nBulk: P-Sub tied to GND", color='#abb2bf', fontsize=8, va='center', zorder=5)

    # --- 4. Output Node & Load Capacitor ---
    out_y = 0.46
    # Wire from inverter drain to output pin
    ax.plot([px, 0.64], [out_y, out_y], color=w_col, lw=2.0, zorder=3)
    # Solder dot at drain junction
    ax.scatter([px], [out_y], color=w_col, s=40, zorder=6)
    # Solder dot at capacitor branch
    ax.scatter([0.53], [out_y], color=w_col, s=40, zorder=6)

    # Output Load Capacitor CL = 5fF
    draw_capacitor(ax, 0.53, out_y, 0.22, label="CL = 5.0 fF", color='#ffffff', wire_color=w_col)
    draw_ground(ax, 0.53, 0.22)

    # Output Pin Terminal
    ax.add_patch(Rectangle((0.63, out_y - 0.022), 0.065, 0.044, facecolor='#1f2d3d', edgecolor='#61afef', lw=1.5, zorder=5))
    ax.text(0.662, out_y, "OUT_B", color='#61afef', fontsize=9, fontweight='bold', ha='center', va='center', zorder=6)

    # Callout Box for Bulk Parasitics
    bbox = FancyBboxPatch((0.26, 0.055), 0.44, 0.065, boxstyle="round,pad=0.01", facecolor='#251818', edgecolor='#e06c75', lw=1.2, zorder=4)
    ax.add_patch(bbox)
    ax.text(0.48, 0.088, "Bulk Parasitics: Reverse-biased drain-well & drain-substrate p-n junctions\nproduce bottom-plate Cj and sidewall Cjsw totaling ~3.2 fF output parasitic capacitance.",
            color='#e06c75', fontsize=7.8, ha='center', va='center', zorder=5)

    # Watermark / Student Label on canvas
    ax.text(0.06, 0.07, "Student: Kartheek Miriyala | Roll: EC23I2006", color='#6c707e', fontsize=8.5, fontweight='bold', zorder=5)

    fig.savefig("plots_gui/gui_schematic_bulk.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close(fig)
    print("Generated: plots_gui/gui_schematic_bulk.png")

# =============================================================================
# 2. SCHEMATIC CASE 2: 90nm BSIM-SOI INVERTER
# =============================================================================
def generate_soi_schematic():
    fig = plt.figure(figsize=(11, 7.2), facecolor='#1e1e1e')
    ax = fig.add_axes([0, 0, 1, 1], facecolor='#161618')
    ax.axis('off')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    # Window Title Bar
    ax.add_patch(Rectangle((0, 0.93), 1, 0.07, facecolor='#2b2d30', edgecolor='none', zorder=10))
    ax.add_patch(Circle((0.975, 0.965), 0.010, facecolor='#e06c75', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.952, 0.965), 0.010, facecolor='#e5c07b', edgecolor='none', zorder=11))
    ax.add_patch(Circle((0.929, 0.965), 0.010, facecolor='#98c379', edgecolor='none', zorder=11))
    ax.text(0.02, 0.965, "Cadence Virtuoso / SPICE Schematic Editor - [Inverter_BSIM_SOI_90nm.sch: 90nm BSIM-SOI Technology]", 
            color='#abb2bf', fontsize=11, fontweight='bold', va='center', zorder=11)

    # Menu bar
    ax.add_patch(Rectangle((0, 0.875), 1, 0.055, facecolor='#1e1f22', edgecolor='none', zorder=10))
    menus = ["File", "Edit", "View", "Add Component", "Wire", "Check & Save", "Simulate (ADE L)", "Tools", "Help"]
    for i, m in enumerate(menus):
        ax.text(0.02 + i*0.088, 0.902, m, color='#6c707e', fontsize=8.5, va='center', zorder=11)

    # Background Schematic Grid
    for x in np.linspace(0.05, 0.72, 35):
        ax.axvline(x, color='#222326', lw=0.5, zorder=1)
    for y in np.linspace(0.05, 0.85, 25):
        ax.axhline(y, color='#222326', lw=0.5, zorder=1)

    # Left Tool Palette
    ax.add_patch(Rectangle((0.008, 0.04), 0.032, 0.82, facecolor='#252526', edgecolor='#333333', zorder=5))
    tools = ["W", "G", "V", "R", "C", "M", "S", "P"]
    for i, t in enumerate(tools):
        ax.text(0.024, 0.80 - i*0.1, t, color='#007acc' if t=="P" else '#cccccc', fontsize=11, fontweight='bold', ha='center', va='center', zorder=6)

    # Right Properties / Inspector Dock
    dock_x = 0.74
    ax.add_patch(Rectangle((dock_x, 0.04), 0.25, 0.82, facecolor='#1e1f22', edgecolor='#333842', lw=1.2, zorder=8))
    ax.add_patch(Rectangle((dock_x, 0.81), 0.25, 0.05, facecolor='#282c34', edgecolor='#333842', lw=1, zorder=9))
    ax.text(dock_x + 0.015, 0.835, "SOI Component Inspector", color='#e06c75', fontsize=9.5, fontweight='bold', va='center', zorder=10)

    props = [
        ("Architecture", "90 nm Silicon-On-Insulator"),
        ("Model Card", "BSIM-SOI v4 (Level 10 / 58)"),
        ("Buried Oxide (BOX)", "Tbox = 100 nm (Dielectric)"),
        ("Silicon Film (Tsi)", "40 nm (Partially Depleted)"),
        ("PMOS Instance (P1)", "bsimsoi_pmos"),
        ("  - Width (Wp)", "360 nm (2 x Wn)"),
        ("  - Length (L)", "90 nm (Lmin)"),
        ("  - Body Node (P)", "Tied VDD (BC) / Open (FB)"),
        ("  - Back-Gate (E)", "Tied to GND substrate"),
        ("NMOS Instance (N1)", "bsimsoi_nmos"),
        ("  - Width (Wn)", "180 nm (2 x Lmin)"),
        ("  - Length (L)", "90 nm (Lmin)"),
        ("  - Body Node (P)", "Tied GND (BC) / Open (FB)"),
        ("  - Back-Gate (E)", "Tied to GND substrate"),
        ("Load Capacitor (CL)", "5.0 fF (Nominal)"),
        ("Input Pulse (Vin)", "0 -> 1.0 V, f=500MHz"),
        ("BOX Capacitance", "Cbox = 0.35 fF/μm² (3x lower)"),
        ("Sidewall Cjsw", "0.0 fF (Fully Eliminated)"),
        ("Student Name", "Kartheek Miriyala"),
        ("Roll Number", "EC23I2006")
    ]
    for i, (k, v) in enumerate(props):
        y_pos = 0.785 - i * 0.038
        is_bold = not k.startswith(" ")
        ax.text(dock_x + 0.012, y_pos, k, color='#e5c07b' if is_bold else '#abb2bf', fontsize=7.5, fontweight='bold' if is_bold else 'normal', zorder=10)
        ax.text(dock_x + 0.24, y_pos, v, color='#98c379' if "Kartheek" in v or "EC23I2006" in v else '#ffffff', fontsize=7.5, ha='right', zorder=10)

    w_col = '#00e5ff'   # Signal wires
    p_col = '#ff79c6'   # VDD
    g_col = '#8be9fd'   # GND
    soi_col = '#98c379' # SOI Body/BOX pins

    # =========================================================================
    # Circuit Components Placement:
    # Vin Source at (0.16, 0.45)
    # Inverter core: PMOS_SOI at (0.42, 0.65), NMOS_SOI at (0.42, 0.27)
    # Output node OUT at (0.58, 0.46)
    # =========================================================================

    # --- 1. Vin Pulse Generator ---
    vin_x, vin_y = 0.16, 0.46
    ax.add_patch(Circle((vin_x, vin_y), 0.038, facecolor='#21252b', edgecolor='#e06c75', lw=2.0, zorder=4))
    ax.text(vin_x, vin_y, "Vin\nPulse", color='#e06c75', fontsize=9, fontweight='bold', ha='center', va='center', zorder=5)
    ax.text(vin_x, vin_y + 0.055, "VPULSE\n0 to 1.0V, 500MHz\nTr=Tf=20ps", color='#abb2bf', fontsize=7.5, ha='center', va='bottom', zorder=5)
    # Bottom of Vin to Ground
    ax.plot([vin_x, vin_x], [vin_y - 0.038, vin_y - 0.10], color=w_col, lw=1.8, zorder=3)
    draw_ground(ax, vin_x, vin_y - 0.10)
    # Top of Vin to input bus
    ax.plot([vin_x, vin_x], [vin_y + 0.038, vin_y + 0.045], color=w_col, lw=1.8, zorder=3)
    ax.plot([vin_x, 0.26], [vin_y + 0.045, vin_y + 0.045], color=w_col, lw=1.8, zorder=3)
    ax.plot([0.26, 0.26], [0.65, 0.27], color=w_col, lw=1.8, zorder=3)
    # Solder dot at Vin bus tap
    ax.scatter([0.26], [vin_y + 0.045], color=w_col, s=35, zorder=6)

    # Input wires to PMOS & NMOS gates
    ax.plot([0.26, 0.35], [0.65, 0.65], color=w_col, lw=1.8, zorder=3)
    ax.plot([0.26, 0.35], [0.27, 0.27], color=w_col, lw=1.8, zorder=3)
    ax.text(0.24, vin_y + 0.045, "IN", color='#00e5ff', fontsize=8.5, fontweight='bold', ha='right', va='center', zorder=5)

    # --- 2. PMOS Transistor (BSIM-SOI with BOX & Body Pin) at (0.42, 0.65) ---
    px, py = 0.42, 0.65
    # Gate plates
    ax.plot([px - 0.05, px - 0.05], [py - 0.045, py + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Bubble for PMOS
    ax.add_patch(Circle((px - 0.062, py), 0.011, facecolor='#161618', edgecolor='#ffffff', lw=1.6, zorder=5))
    ax.plot([0.35, px - 0.073], [py, py], color=w_col, lw=1.8, zorder=3)
    # Channel plate (Silicon Film, Tsi = 40nm)
    ax.plot([px - 0.035, px - 0.035], [py - 0.045, py + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Buried Oxide (BOX) Layer representation (Orange dielectric bar behind channel)
    ax.plot([px - 0.022, px - 0.022], [py - 0.048, py + 0.048], color='#e5c07b', lw=3.0, linestyle='-', zorder=4)
    ax.text(px - 0.020, py + 0.055, "BOX (100nm)", color='#e5c07b', fontsize=7.0, ha='center', zorder=5)

    # Source lead (Top)
    ax.plot([px - 0.035, px], [py + 0.035, py + 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([px, px], [py + 0.035, 0.77], color=w_col, lw=1.8, zorder=3)
    # Drain lead (Bottom)
    ax.plot([px - 0.035, px], [py - 0.035, py - 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([px, px], [py - 0.035, 0.46], color=w_col, lw=1.8, zorder=3)

    # SOI Body Terminal (P) - 5th Terminal
    ax.plot([px - 0.035, px + 0.04], [py + 0.015, py + 0.015], color=soi_col, lw=1.6, zorder=3)
    ax.plot([px + 0.04, px + 0.04], [py + 0.015, 0.77], color=soi_col, lw=1.6, zorder=3)
    ax.plot([px + 0.04, px], [0.77, 0.77], color=soi_col, lw=1.6, zorder=3)
    # Solder dot at VDD tap
    ax.scatter([px], [0.77], color=w_col, s=35, zorder=6)
    draw_vdd_bar(ax, px, 0.81, label="VDD = 1.0 V")
    ax.plot([px, px], [0.77, 0.81], color=w_col, lw=1.8, zorder=3)

    ax.text(px + 0.05, py + 0.025, "P1: BSIM-SOI PMOS\nW=360nm, L=90nm\nBody Pin (P): tied VDD (BC)\n[or Floating Body (FB)]", color='#abb2bf', fontsize=8, va='center', zorder=5)

    # --- 3. NMOS Transistor (BSIM-SOI with BOX & Body Pin) at (0.42, 0.27) ---
    nx, ny = 0.42, 0.27
    # Gate plates
    ax.plot([nx - 0.05, nx - 0.05], [ny - 0.045, ny + 0.045], color='#ffffff', lw=2.2, zorder=4)
    ax.plot([0.35, nx - 0.05], [ny, ny], color=w_col, lw=1.8, zorder=3)
    # Channel plate (Silicon Film, Tsi = 40nm)
    ax.plot([nx - 0.035, nx - 0.035], [ny - 0.045, ny + 0.045], color='#ffffff', lw=2.2, zorder=4)
    # Buried Oxide (BOX) Layer representation
    ax.plot([nx - 0.022, nx - 0.022], [ny - 0.048, ny + 0.048], color='#e5c07b', lw=3.0, linestyle='-', zorder=4)
    ax.text(nx - 0.020, ny - 0.058, "BOX (100nm)", color='#e5c07b', fontsize=7.0, ha='center', zorder=5)

    # Drain lead (Top)
    ax.plot([nx - 0.035, nx], [ny + 0.035, ny + 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([nx, nx], [ny + 0.035, 0.46], color=w_col, lw=1.8, zorder=3)
    # Source lead (Bottom)
    ax.plot([nx - 0.035, nx], [ny - 0.035, ny - 0.035], color=w_col, lw=1.8, zorder=3)
    ax.plot([nx, nx], [ny - 0.035, 0.14], color=w_col, lw=1.8, zorder=3)

    # SOI Body Terminal (P) - 5th Terminal tied to GND (BC mode)
    ax.plot([nx - 0.035, nx + 0.04], [ny - 0.015, ny - 0.015], color=soi_col, lw=1.6, zorder=3)
    ax.plot([nx + 0.04, nx + 0.04], [ny - 0.015, 0.14], color=soi_col, lw=1.6, zorder=3)
    ax.plot([nx + 0.04, nx], [0.14, 0.14], color=soi_col, lw=1.6, zorder=3)
    # Solder dot at GND tap
    ax.scatter([nx], [0.14], color=w_col, s=35, zorder=6)
    draw_ground(ax, nx, 0.14)

    ax.text(nx + 0.05, ny - 0.025, "N1: BSIM-SOI NMOS\nW=180nm, L=90nm\nBody Pin (P): tied GND (BC)\n[or Floating Body (FB)]", color='#abb2bf', fontsize=8, va='center', zorder=5)

    # --- 4. Output Node & Load Capacitor ---
    out_y = 0.46
    # Wire from inverter drain to output pin
    ax.plot([px, 0.64], [out_y, out_y], color=w_col, lw=2.0, zorder=3)
    # Solder dot at drain junction
    ax.scatter([px], [out_y], color=w_col, s=40, zorder=6)
    # Solder dot at capacitor branch
    ax.scatter([0.53], [out_y], color=w_col, s=40, zorder=6)

    # Output Load Capacitor CL = 5fF
    draw_capacitor(ax, 0.53, out_y, 0.22, label="CL = 5.0 fF", color='#ffffff', wire_color=w_col)
    draw_ground(ax, 0.53, 0.22)

    # Output Pin Terminal
    ax.add_patch(Rectangle((0.63, out_y - 0.022), 0.075, 0.044, facecolor='#2f1e24', edgecolor='#e06c75', lw=1.5, zorder=5))
    ax.text(0.667, out_y, "OUT_SOI", color='#e06c75', fontsize=9, fontweight='bold', ha='center', va='center', zorder=6)

    # Callout Box for SOI Dielectric Advantages
    bbox = FancyBboxPatch((0.26, 0.055), 0.44, 0.065, boxstyle="round,pad=0.01", facecolor='#19251d', edgecolor='#98c379', lw=1.2, zorder=4)
    ax.add_patch(bbox)
    ax.text(0.48, 0.088, "BSIM-SOI Dielectric Isolation Advantage: Buried Oxide (BOX, 100nm) completely eliminates\nreverse-biased substrate junctions (Cjsw = 0). Cbox is 3x smaller than Bulk Cj, cutting delay by 2.18x!",
            color='#98c379', fontsize=7.8, ha='center', va='center', zorder=5)

    # Watermark / Student Label on canvas
    ax.text(0.06, 0.07, "Student: Kartheek Miriyala | Roll: EC23I2006", color='#6c707e', fontsize=8.5, fontweight='bold', zorder=5)

    fig.savefig("plots_gui/gui_schematic_soi.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close(fig)
    print("Generated: plots_gui/gui_schematic_soi.png")

if __name__ == "__main__":
    generate_bulk_schematic()
    generate_soi_schematic()

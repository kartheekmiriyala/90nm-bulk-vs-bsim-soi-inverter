import os
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon

os.makedirs("plots_gui", exist_ok=True)

fig = plt.figure(figsize=(13, 8.0), facecolor='#121316')
ax = fig.add_axes([0, 0, 1, 1], facecolor='#16171b')
ax.axis('off')
ax.set_xlim(0, 13)
ax.set_ylim(0, 8.0)

# Colors
c_bg_panel = '#1e2127'
c_border = '#333842'
c_title = '#61afef'
c_text = '#e5c07b'
c_white = '#ffffff'
c_sub = '#abb2bf'
c_wire = '#00e5ff'
c_soi = '#98c379'
c_box = '#d19a66'
c_bulk = '#e06c75'
c_vdd = '#ff79c6'
c_gnd = '#8be9fd'

# Main Header
ax.add_patch(Rectangle((0, 7.35), 13, 0.65, facecolor='#21252b', edgecolor='none'))
ax.text(6.5, 7.70, "BSIM-SOI (Silicon-On-Insulator) Inverter Architecture & Device Physics", 
        color='#61afef', fontsize=14, fontweight='bold', ha='center', va='center')
ax.text(6.5, 7.46, "Comparative Analysis: Berkeley BSIM-SOI Level 10/58 vs. Standard Bulk 90nm | Kartheek Miriyala (EC23I2006)", 
        color='#98c379', fontsize=9.5, ha='center', va='center')

# =============================================================================
# PANEL 1 (LEFT): BSIM-SOI INVERTER CIRCUIT SCHEMATIC (5-TERMINAL MODEL)
# =============================================================================
ax.add_patch(FancyBboxPatch((0.4, 0.4), 6.0, 6.7, boxstyle="round,pad=0.15", facecolor=c_bg_panel, edgecolor=c_soi, lw=1.5))
ax.text(3.4, 6.85, "1. BSIM-SOI Inverter Circuit Topology (5-Terminal)", color=c_soi, fontsize=11, fontweight='bold', ha='center')
ax.text(3.4, 6.60, "Berkeley BSIMSOI v4 (LEVEL 10/58) Terminal Connectivity", color=c_sub, fontsize=8, ha='center')

# VDD Bar Top
ax.plot([3.0, 3.8], [6.2, 6.2], color=c_white, lw=2.2)
ax.text(3.4, 6.32, "VDD = 1.0 V", color=c_vdd, fontsize=9.5, fontweight='bold', ha='center')

# PMOS SOI at y = 5.0
px, py = 3.4, 5.0
# Gate Plate & Bubble
ax.plot([px - 0.7, px - 0.7], [py - 0.5, py + 0.5], color=c_white, lw=2.5)
ax.add_patch(Circle((px - 0.85, py), 0.12, facecolor='#16171b', edgecolor=c_white, lw=1.8))
# Channel Plate (Silicon film)
ax.plot([px - 0.5, px - 0.5], [py - 0.5, py + 0.5], color=c_white, lw=2.5)
# Buried Oxide (BOX) Layer Line behind channel
ax.plot([px - 0.35, px - 0.35], [py - 0.55, py + 0.55], color=c_box, lw=4.0, linestyle='-')
ax.text(px - 0.35, py + 0.70, "BOX (100nm)", color=c_box, fontsize=7.5, fontweight='bold', ha='center')

# PMOS Source to VDD
ax.plot([px - 0.5, px], [py + 0.4, py + 0.4], color=c_wire, lw=2)
ax.plot([px, px], [py + 0.4, 6.2], color=c_wire, lw=2)
# PMOS Drain to Out
ax.plot([px - 0.5, px], [py - 0.4, py - 0.4], color=c_wire, lw=2)
ax.plot([px, px], [py - 0.4, 3.5], color=c_wire, lw=2)

# Body Terminal (P) - 5th Terminal (Body Contacted)
ax.plot([px - 0.5, px + 0.6], [py + 0.1, py + 0.1], color=c_soi, lw=1.8)
ax.plot([px + 0.6, px + 0.6], [py + 0.1, 6.0], color=c_soi, lw=1.8)
ax.plot([px + 0.6, px], [6.0, 6.0], color=c_soi, lw=1.8)
ax.scatter([px], [6.0], color=c_wire, s=35, zorder=5)

# Back-Gate / Substrate Terminal (E) - 4th Terminal tied to GND
ax.plot([px - 0.25, px + 0.9], [py - 0.2, py - 0.2], color='#61afef', lw=1.5, linestyle=':')
ax.text(px + 1.0, py - 0.2, "Back-Gate (E) -> GND", color='#61afef', fontsize=7.0, va='center')

ax.text(px + 0.75, py + 0.3, "Body Pin (P):\n* BC Mode: Tied to VDD\n* FB Mode: Left Floating", 
        color=c_soi, fontsize=7.5, va='center')

# NMOS SOI at y = 2.0
nx, ny = 3.4, 2.0
# Gate Plate
ax.plot([nx - 0.7, nx - 0.7], [ny - 0.5, ny + 0.5], color=c_white, lw=2.5)
# Channel Plate (Silicon film)
ax.plot([nx - 0.5, nx - 0.5], [ny - 0.5, ny + 0.5], color=c_white, lw=2.5)
# Buried Oxide (BOX) Layer Line
ax.plot([nx - 0.35, nx - 0.35], [ny - 0.55, ny + 0.55], color=c_box, lw=4.0, linestyle='-')
ax.text(nx - 0.35, ny - 0.70, "BOX (100nm)", color=c_box, fontsize=7.5, fontweight='bold', ha='center')

# NMOS Drain to Out
ax.plot([nx - 0.5, nx], [ny + 0.4, ny + 0.4], color=c_wire, lw=2)
ax.plot([nx, nx], [ny + 0.4, 3.5], color=c_wire, lw=2)
# NMOS Source to GND
ax.plot([nx - 0.5, nx], [ny - 0.4, ny - 0.4], color=c_wire, lw=2)
ax.plot([nx, nx], [ny - 0.4, 1.0], color=c_wire, lw=2)

# Body Terminal (P) - 5th Terminal tied to GND (BC mode)
ax.plot([nx - 0.5, nx + 0.6], [ny - 0.1, ny - 0.1], color=c_soi, lw=1.8)
ax.plot([nx + 0.6, nx + 0.6], [ny - 0.1, 1.2], color=c_soi, lw=1.8)
ax.plot([nx + 0.6, nx], [1.2, 1.2], color=c_soi, lw=1.8)
ax.scatter([nx], [1.2], color=c_wire, s=35, zorder=5)

# Back-Gate / Substrate Terminal (E)
ax.plot([nx - 0.25, nx + 0.9], [ny + 0.2, ny + 0.2], color='#61afef', lw=1.5, linestyle=':')
ax.text(nx + 1.0, ny + 0.2, "Back-Gate (E) -> GND", color='#61afef', fontsize=7.0, va='center')

ax.text(nx + 0.75, ny - 0.3, "Body Pin (P):\n* BC Mode: Tied to GND\n* FB Mode: Left Floating", 
        color=c_soi, fontsize=7.5, va='center')

# GND Symbol Bottom
ax.plot([nx - 0.3, nx + 0.3], [1.0, 1.0], color=c_white, lw=2.2)
ax.plot([nx - 0.2, nx + 0.2], [0.88, 0.88], color=c_white, lw=1.8)
ax.plot([nx - 0.1, nx + 0.1], [0.76, 0.76], color=c_white, lw=1.4)
ax.text(nx, 0.55, "0 (GND)", color=c_gnd, fontsize=8.5, ha='center')

# Common Input Vin
ax.plot([1.2, 2.0], [3.5, 3.5], color=c_wire, lw=2)
ax.plot([2.0, 2.0], [5.0, 2.0], color=c_wire, lw=2)
ax.plot([2.0, px - 0.97], [5.0, 5.0], color=c_wire, lw=2)
ax.plot([2.0, nx - 0.7], [2.0, 2.0], color=c_wire, lw=2)
ax.scatter([2.0], [3.5], color=c_wire, s=35, zorder=5)

# Vin pin
ax.add_patch(FancyBboxPatch((0.7, 3.3), 0.7, 0.4, boxstyle="round,pad=0.05", facecolor='#21252b', edgecolor=c_wire, lw=1.5))
ax.text(1.05, 3.5, "VIN", color=c_wire, fontsize=8.5, fontweight='bold', ha='center', va='center')

# Common Output Vout & Load Capacitor
ax.plot([px, 5.0], [3.5, 3.5], color=c_wire, lw=2)
ax.scatter([px], [3.5], color=c_wire, s=40, zorder=5)
ax.scatter([4.5], [3.5], color=c_wire, s=35, zorder=5)

# Load Capacitor CL = 5fF
ax.plot([4.5, 4.5], [3.5, 2.7], color=c_wire, lw=1.8)
ax.plot([4.3, 4.7], [2.7, 2.7], color=c_white, lw=2.2)
ax.plot([4.3, 4.7], [2.55, 2.55], color=c_white, lw=2.2)
ax.plot([4.5, 4.5], [2.55, 2.1], color=c_wire, lw=1.8)
# Cap ground
ax.plot([4.35, 4.65], [2.1, 2.1], color=c_white, lw=1.8)
ax.plot([4.4, 4.6], [2.0, 2.0], color=c_white, lw=1.4)
ax.text(4.8, 2.62, "CL = 5 fF", color='#ffb86c', fontsize=8.0, va='center')

# Vout Pin
ax.add_patch(FancyBboxPatch((4.9, 3.3), 1.0, 0.4, boxstyle="round,pad=0.05", facecolor='#2c1e23', edgecolor=c_soi, lw=1.5))
ax.text(5.4, 3.5, "VOUT_SOI", color=c_soi, fontsize=8.5, fontweight='bold', ha='center', va='center')

# =============================================================================
# PANEL 2 (RIGHT): CROSS-SECTION PHYSICS - BULK VS. BSIM-SOI
# =============================================================================
ax.add_patch(FancyBboxPatch((6.6, 0.4), 6.0, 6.7, boxstyle="round,pad=0.15", facecolor=c_bg_panel, edgecolor=c_box, lw=1.5))
ax.text(9.6, 6.85, "2. Physical Device Structure & BOX Layer Isolation", color=c_box, fontsize=11, fontweight='bold', ha='center')
ax.text(9.6, 6.60, "Why BSIM-SOI Eliminates Parasitic Capacitance & Boosts Speed", color=c_sub, fontsize=8, ha='center')

# --- Sub-panel A: Standard Bulk CMOS Cross Section ---
ax.add_patch(Rectangle((7.0, 4.0), 5.2, 2.4, facecolor='#1a1f26', edgecolor='#475467', lw=1))
ax.text(7.2, 6.15, "Standard 90nm Bulk CMOS Transistor:", color=c_bulk, fontsize=9, fontweight='bold')

# P-Substrate
ax.add_patch(Rectangle((7.2, 4.2), 4.8, 1.1, facecolor='#282a36', edgecolor='none'))
ax.text(9.6, 4.35, "P-Type Silicon Substrate (Tied to GND)", color='#abb2bf', fontsize=7.5, ha='center')

# Source & Drain n+ diffusions
ax.add_patch(Rectangle((7.5, 4.8), 0.9, 0.5, facecolor='#44475a', edgecolor='#6272a4'))
ax.text(7.95, 5.05, "n+ Source", color=c_white, fontsize=7.0, ha='center')
ax.add_patch(Rectangle((9.8, 4.8), 0.9, 0.5, facecolor='#44475a', edgecolor='#6272a4'))
ax.text(10.25, 5.05, "n+ Drain", color=c_white, fontsize=7.0, ha='center')

# Gate Oxide & Poly Gate
ax.add_patch(Rectangle((8.6, 5.3), 1.0, 0.1, facecolor='#e5c07b', edgecolor='none')) # Tox
ax.add_patch(Rectangle((8.6, 5.4), 1.0, 0.4, facecolor='#bd93f9', edgecolor=c_white)) # Poly
ax.text(9.1, 5.60, "Gate (L=90n)", color=c_white, fontsize=7.0, ha='center')

# Reverse-biased p-n junction parasitics callout
ax.plot([10.25, 11.2], [4.8, 4.8], color=c_bulk, lw=1.5, linestyle='--')
ax.text(11.3, 4.8, "Deep p-n junction depletion layer:\n* Bottom plate Cj = 0.95 fF/μm²\n* Sidewall perimeter Cjsw = 0.22 fF/μm\nTotal output parasitics ≈ 3.2 fF!", 
        color=c_bulk, fontsize=7.2, va='center')

# --- Sub-panel B: 90nm BSIM-SOI Cross Section ---
ax.add_patch(Rectangle((7.0, 0.8), 5.2, 2.9, facecolor='#1b241e', edgecolor=c_soi, lw=1))
ax.text(7.2, 3.45, "90nm Silicon-On-Insulator (BSIM-SOI) Transistor:", color=c_soi, fontsize=9, fontweight='bold')

# Handle Wafer Substrate
ax.add_patch(Rectangle((7.2, 0.95), 4.8, 0.5, facecolor='#21222c', edgecolor='none'))
ax.text(9.6, 1.15, "Silicon Handle Wafer (Substrate Node E)", color='#6272a4', fontsize=7.0, ha='center')

# BURIED OXIDE (BOX) LAYER - 100nm SiO2
ax.add_patch(Rectangle((7.2, 1.50), 4.8, 0.45, facecolor=c_box, edgecolor='#ffb86c', lw=1.2))
ax.text(9.6, 1.72, "BURIED OXIDE (BOX) DIELECTRIC LAYER: Tbox = 100 nm (SiO2)", 
        color='#181a1f', fontsize=8.0, fontweight='bold', ha='center', va='center')

# Active Silicon Film - 40nm (Resting on BOX)
ax.add_patch(Rectangle((7.2, 1.98), 4.8, 0.45, facecolor='#282a36', edgecolor='none'))

# Source & Drain extending all the way to the BOX!
ax.add_patch(Rectangle((7.5, 1.98), 0.9, 0.45, facecolor='#50fa7b', edgecolor=c_white))
ax.text(7.95, 2.20, "n+ Source", color='#000000', fontsize=7.0, fontweight='bold', ha='center')
ax.add_patch(Rectangle((9.8, 1.98), 0.9, 0.45, facecolor='#50fa7b', edgecolor=c_white))
ax.text(10.25, 2.20, "n+ Drain", color='#000000', fontsize=7.0, fontweight='bold', ha='center')

# Channel Body (Silicon Film)
ax.add_patch(Rectangle((8.6, 1.98), 1.0, 0.45, facecolor='#44475a', edgecolor='none'))
ax.text(9.1, 2.20, "Body (Tsi=40n)", color=c_white, fontsize=6.8, ha='center')

# Gate Oxide & Poly Gate
ax.add_patch(Rectangle((8.6, 2.45), 1.0, 0.08, facecolor='#e5c07b', edgecolor='none'))
ax.add_patch(Rectangle((8.6, 2.55), 1.0, 0.35, facecolor='#bd93f9', edgecolor=c_white))
ax.text(9.1, 2.72, "Gate (L=90n)", color=c_white, fontsize=7.0, ha='center')

# SOI Physics Benefits Callout
ax.plot([10.25, 11.2], [1.98, 1.98], color=c_soi, lw=1.5, linestyle='--')
ax.text(11.3, 2.20, "Dielectric Isolation Physics:\n* Drain hits BOX -> Cjsw = 0.0 fF!\n* Cbox = 0.35 fF/μm² (>3x lower!)\n* Speedup: 2.18x (BC) / 3.10x (FB)", 
        color=c_soi, fontsize=7.2, va='center', fontweight='bold')

fig.savefig("plots_gui/bsim_soi_inverter_diagram.png", dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)
print("Saved plots_gui/bsim_soi_inverter_diagram.png")

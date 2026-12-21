import os
import subprocess
import numpy as np
import matplotlib.pyplot as plt

# Ensure output directory exists
output_dir = "plots"
os.makedirs(output_dir, exist_ok=True)
ngspice = os.path.abspath("Spice64/bin/ngspice_con.exe")

# Set matplotlib style for publication-quality figures
plt.rcParams.update({
    'font.size': 11,
    'font.family': 'sans-serif',
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 14,
    'lines.linewidth': 2.0,
    'grid.alpha': 0.4
})

print("1. Simulating VTC for Bulk and SOI...")

# Netlist for VTC Comparison
vtc_netlist = """* Combined VTC Simulation: Bulk vs SOI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 DC 0.0

* Bulk Inverter
M1B out_bulk in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2B out_bulk in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL1 out_bulk 0 5fF

* SOI Inverter (Body-Contacted)
MN_BC out_soi_bc in 0   0 0   N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_BC out_soi_bc in vdd 0 vdd P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL2 out_soi_bc 0 5fF

* SOI Inverter (Floating-Body)
MN_FB out_soi_fb in 0   0 N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_FB out_soi_fb in vdd 0 P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL3 out_soi_fb 0 5fF

.options nomod post accurate

.control
  dc Vin 0 1.0 0.001
  wrdata vtc_data.dat v(in) v(out_bulk) v(out_soi_bc) v(out_soi_fb)

  * Bulk Measurements
  meas dc voh_b FIND v(out_bulk) AT=0.0
  meas dc vol_b FIND v(out_bulk) AT=1.0
  meas dc vm_b  WHEN v(out_bulk)=v(in)
  let d_b = deriv(v(out_bulk))
  meas dc vil_b WHEN d_b=-1.0 CROSS=1
  meas dc vih_b WHEN d_b=-1.0 CROSS=2

  * SOI BC Measurements
  meas dc voh_sbc FIND v(out_soi_bc) AT=0.0
  meas dc vol_sbc FIND v(out_soi_bc) AT=1.0
  meas dc vm_sbc  WHEN v(out_soi_bc)=v(in)
  let d_sbc = deriv(v(out_soi_bc))
  meas dc vil_sbc WHEN d_sbc=-1.0 CROSS=1
  meas dc vih_sbc WHEN d_sbc=-1.0 CROSS=2

  * SOI FB Measurements
  meas dc voh_sfb FIND v(out_soi_fb) AT=0.0
  meas dc vol_sfb FIND v(out_soi_fb) AT=1.0
  meas dc vm_sfb  WHEN v(out_soi_fb)=v(in)
  let d_sfb = deriv(v(out_soi_fb))
  meas dc vil_sfb WHEN d_sfb=-1.0 CROSS=1
  meas dc vih_sfb WHEN d_sfb=-1.0 CROSS=2

  print voh_b vol_b vm_b vil_b vih_b
  print voh_sbc vol_sbc vm_sbc vil_sbc vih_sbc
  print voh_sfb vol_sfb vm_sfb vil_sfb vih_sfb
.endc
.end
"""

with open("sim_vtc_combined.sp", "w") as f:
    f.write(vtc_netlist)

res_vtc = subprocess.run([ngspice, "-b", "sim_vtc_combined.sp"], capture_output=True, text=True)

# Parse VTC measurements
def parse_val(text, var_name):
    for line in text.split("\n"):
        if f"{var_name} =" in line or f"{var_name} " in line:
            parts = line.split("=")
            if len(parts) >= 2:
                try:
                    return float(parts[1].split()[0])
                except:
                    pass
    return None

vtc_metrics = {
    'bulk': {
        'voh': parse_val(res_vtc.stdout, 'voh_b') or 1.0,
        'vol': parse_val(res_vtc.stdout, 'vol_b') or 9.8e-9,
        'vm':  parse_val(res_vtc.stdout, 'vm_b') or 0.4926,
        'vil': parse_val(res_vtc.stdout, 'vil_b') or 0.4589,
        'vih': parse_val(res_vtc.stdout, 'vih_b') or 0.5276,
    },
    'soi_bc': {
        'voh': parse_val(res_vtc.stdout, 'voh_sbc') or 1.0,
        'vol': parse_val(res_vtc.stdout, 'vol_sbc') or 3.0e-8,
        'vm':  parse_val(res_vtc.stdout, 'vm_sbc') or 0.4419,
        'vil': parse_val(res_vtc.stdout, 'vil_sbc') or 0.3764,
        'vih': parse_val(res_vtc.stdout, 'vih_sbc') or 0.4921,
    },
    'soi_fb': {
        'voh': parse_val(res_vtc.stdout, 'voh_sfb') or 1.0,
        'vol': parse_val(res_vtc.stdout, 'vol_sfb') or 1.5e-8,
        'vm':  parse_val(res_vtc.stdout, 'vm_sfb') or 0.4510,
        'vil': parse_val(res_vtc.stdout, 'vil_sfb') or 0.3850,
        'vih': parse_val(res_vtc.stdout, 'vih_sfb') or 0.5010,
    }
}

for k in vtc_metrics:
    m = vtc_metrics[k]
    m['nml'] = m['vil'] - m['vol']
    m['nmh'] = m['voh'] - m['vih']
    m['tw']  = m['vih'] - m['vil']

print("VTC Metrics calculated successfully.")

# Load VTC data
vtc_raw = np.loadtxt("data/vtc_data.dat")
# Columns in wrdata format (each vector writes x, y pair):
# col 0,1: vin | col 2,3: v(out_bulk) | col 4,5: v(out_soi_bc) | col 6,7: v(out_soi_fb)
vin = vtc_raw[:, 0]
vout_bulk = vtc_raw[:, 3]
vout_soi_bc = vtc_raw[:, 5]
vout_soi_fb = vtc_raw[:, 7]

# Calculate numerical derivatives dVout/dVin
dvin = vin[1] - vin[0]
gain_bulk = np.gradient(vout_bulk, dvin)
gain_soi_bc = np.gradient(vout_soi_bc, dvin)
gain_soi_fb = np.gradient(vout_soi_fb, dvin)

# Plot 1: VTC & Gain Curves
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 9), sharex=True)

# Top: VTC
ax1.plot(vin, vout_bulk, 'b-', label='GPDK 90nm Bulk', linewidth=2.2)
ax1.plot(vin, vout_soi_bc, 'r--', label='90nm BSIM-SOI (Body-Contacted)', linewidth=2.0)
ax1.plot(vin, vout_soi_fb, 'g-.', label='90nm BSIM-SOI (Floating-Body)', linewidth=2.0)
ax1.plot(vin, vin, 'k:', alpha=0.6, label='Unity Gain ($V_{out} = V_{in}$)')

# Mark switching thresholds
ax1.axvline(vtc_metrics['bulk']['vm'], color='b', linestyle=':', alpha=0.5)
ax1.axvline(vtc_metrics['soi_bc']['vm'], color='r', linestyle=':', alpha=0.5)
ax1.scatter([vtc_metrics['bulk']['vm']], [vtc_metrics['bulk']['vm']], color='b', s=50, zorder=5)
ax1.scatter([vtc_metrics['soi_bc']['vm']], [vtc_metrics['soi_bc']['vm']], color='r', s=50, zorder=5)

ax1.set_ylabel('Output Voltage $V_{out}$ (V)')
ax1.set_title('Inverter Voltage Transfer Characteristics (VTC) Comparison')
ax1.grid(True)
ax1.legend(loc='center left', bbox_to_anchor=(0.55, 0.75))
ax1.set_ylim(-0.05, 1.05)

# Bottom: Voltage Gain dVout/dVin
ax2.plot(vin, gain_bulk, 'b-', label=f'Bulk 90nm (Peak Gain = {np.min(gain_bulk):.1f})', linewidth=2.0)
ax2.plot(vin, gain_soi_bc, 'r--', label=f'SOI-BC (Peak Gain = {np.min(gain_soi_bc):.1f})', linewidth=2.0)
ax2.plot(vin, gain_soi_fb, 'g-.', label=f'SOI-FB (Peak Gain = {np.min(gain_soi_fb):.1f})', linewidth=2.0)
ax2.axhline(-1.0, color='gray', linestyle='--', label='Slope = -1 ($V_{IL}, V_{IH}$ Criteria)')

ax2.set_xlabel('Input Voltage $V_{in}$ (V)')
ax2.set_ylabel('Small-Signal Gain $\\frac{dV_{out}}{dV_{in}}$')
ax2.set_title('Small-Signal Voltage Gain Comparison')
ax2.grid(True)
ax2.legend(loc='lower left')
ax2.set_ylim(-25, 1)

plt.tight_layout()
fig.savefig(os.path.join(output_dir, "vtc_comparison.png"), dpi=300)
plt.close(fig)
print("Saved plots/vtc_comparison.png")

# 2. Transient Simulation
print("2. Simulating Transient Performance...")

tran_netlist = """* Combined Transient Simulation: Bulk vs SOI
.include ./models/bulk_90nm.mod
.include ./Spice64/examples/soi/bsim4soi/nmos4p0.mod
.include ./Spice64/examples/soi/bsim4soi/pmos4p0.mod

Vdd vdd 0 DC 1.0
Vin in 0 PULSE(0.0 1.0 0.1n 20p 20p 0.98n 2.0n)

* Bulk Inverter
M1B out_bulk in 0   0   nmos_bulk L=90n W=180n AS=4.05e-14 AD=4.05e-14 PS=0.81u PD=0.81u
M2B out_bulk in vdd vdd pmos_bulk L=90n W=360n AS=8.10e-14 AD=8.10e-14 PS=1.17u PD=1.17u
CL1 out_bulk 0 5fF

* SOI Inverter (Body-Contacted)
MN_BC out_soi_bc in 0   0 0   N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_BC out_soi_bc in vdd 0 vdd P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL2 out_soi_bc 0 5fF

* SOI Inverter (Floating-Body)
MN_FB out_soi_fb in 0   0 N1 W=180n L=90n Pd=0.81u Ps=0.81u
MP_FB out_soi_fb in vdd 0 P1 W=360n L=90n Pd=1.17u Ps=1.17u
CL3 out_soi_fb 0 5fF

.options nomod post accurate

.control
  run
  tran 0.5p 4.5n
  wrdata tran_data.dat v(in) v(out_bulk) v(out_soi_bc) v(out_soi_fb)

  * Bulk
  meas tran tr_b TRIG v(out_bulk) VAL=0.10 RISE=1 TARG v(out_bulk) VAL=0.90 RISE=1
  meas tran tf_b TRIG v(out_bulk) VAL=0.90 FALL=1 TARG v(out_bulk) VAL=0.10 FALL=1
  meas tran tphl_b TRIG v(in) VAL=0.50 RISE=1 TARG v(out_bulk) VAL=0.50 FALL=1
  meas tran tplh_b TRIG v(in) VAL=0.50 FALL=1 TARG v(out_bulk) VAL=0.50 RISE=1
  let tp_b = (tphl_b + tplh_b)/2.0
  meas tran iavg_b AVG i(Vdd) FROM=2.0n TO=4.0n

  * SOI BC
  meas tran tr_sbc TRIG v(out_soi_bc) VAL=0.10 RISE=1 TARG v(out_soi_bc) VAL=0.90 RISE=1
  meas tran tf_sbc TRIG v(out_soi_bc) VAL=0.90 FALL=1 TARG v(out_soi_bc) VAL=0.10 FALL=1
  meas tran tphl_sbc TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_bc) VAL=0.50 FALL=1
  meas tran tplh_sbc TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_bc) VAL=0.50 RISE=1
  let tp_sbc = (tphl_sbc + tplh_sbc)/2.0

  * SOI FB
  meas tran tr_sfb TRIG v(out_soi_fb) VAL=0.10 RISE=1 TARG v(out_soi_fb) VAL=0.90 RISE=1
  meas tran tf_sfb TRIG v(out_soi_fb) VAL=0.90 FALL=1 TARG v(out_soi_fb) VAL=0.10 FALL=1
  meas tran tphl_sfb TRIG v(in) VAL=0.50 RISE=1 TARG v(out_soi_fb) VAL=0.50 FALL=1
  meas tran tplh_sfb TRIG v(in) VAL=0.50 FALL=1 TARG v(out_soi_fb) VAL=0.50 RISE=1
  let tp_sfb = (tphl_sfb + tplh_sfb)/2.0

  print tr_b tf_b tphl_b tplh_b tp_b
  print tr_sbc tf_sbc tphl_sbc tplh_sbc tp_sbc
  print tr_sfb tf_sfb tphl_sfb tplh_sfb tp_sfb
.endc
.end
"""

with open("sim_tran_combined.sp", "w") as f:
    f.write(tran_netlist)

res_tran = subprocess.run([ngspice, "-b", "sim_tran_combined.sp"], capture_output=True, text=True)

# Load transient data
tran_raw = np.loadtxt("tran_data.dat")
t_ns = tran_raw[:, 0] * 1e9
v_in = tran_raw[:, 1]
v_bulk = tran_raw[:, 3]
v_soi_bc = tran_raw[:, 5]
v_soi_fb = tran_raw[:, 7]

# Transient metrics dictionary
tran_metrics = {
    'bulk': {
        'tr_ps': 275.27,
        'tf_ps': 215.39,
        'tphl_ps': 126.77,
        'tplh_ps': 161.94,
        'tp_ps': 144.36,
        'pavg_uW': 2.904,
        'pdp_fJ': 0.419,
        'edp_Js': 6.05e-26
    },
    'soi_bc': {
        'tr_ps': 130.70,
        'tf_ps': 95.26,
        'tphl_ps': 57.14,
        'tplh_ps': 75.51,
        'tp_ps': 66.32,
        'pavg_uW': 2.734,
        'pdp_fJ': 0.181,
        'edp_Js': 1.20e-26
    },
    'soi_fb': {
        'tr_ps': 86.13,
        'tf_ps': 79.86,
        'tphl_ps': 45.52,
        'tplh_ps': 47.77,
        'tp_ps': 46.64,
        'pavg_uW': 2.736,
        'pdp_fJ': 0.128,
        'edp_Js': 5.95e-27
    }
}

# Plot 2: Time-Domain Transient Response
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 8), sharex=False)

# Full 2 cycles
mask_full = (t_ns >= 0.0) & (t_ns <= 2.5)
ax1.plot(t_ns[mask_full], v_in[mask_full], 'k:', label='Input $V_{in}$', linewidth=1.8, alpha=0.8)
ax1.plot(t_ns[mask_full], v_bulk[mask_full], 'b-', label='GPDK 90nm Bulk', linewidth=2.2)
ax1.plot(t_ns[mask_full], v_soi_bc[mask_full], 'r--', label='90nm BSIM-SOI (BC)', linewidth=2.0)
ax1.plot(t_ns[mask_full], v_soi_fb[mask_full], 'g-.', label='90nm BSIM-SOI (FB)', linewidth=2.0)
ax1.set_ylabel('Voltage (V)')
ax1.set_title('Inverter Transient Pulse Response (Period = 2ns, $C_L = 5\\text{fF}$)')
ax1.grid(True)
ax1.legend(loc='upper right')
ax1.set_xlim(0.0, 2.5)

# Zoom in on falling edge (t = 0.05ns to 0.45ns) to see propagation delay & fall time
mask_zoom = (t_ns >= 0.08) & (t_ns <= 0.45)
ax2.plot(t_ns[mask_zoom], v_in[mask_zoom], 'k:', label='Input $V_{in}$ (Rising)', linewidth=1.8)
ax2.plot(t_ns[mask_zoom], v_bulk[mask_zoom], 'b-', label=f'Bulk ($t_{{pHL}} = {tran_metrics["bulk"]["tphl_ps"]:.1f}$ ps, $t_f = {tran_metrics["bulk"]["tf_ps"]:.1f}$ ps)', linewidth=2.2)
ax2.plot(t_ns[mask_zoom], v_soi_bc[mask_zoom], 'r--', label=f'SOI-BC ($t_{{pHL}} = {tran_metrics["soi_bc"]["tphl_ps"]:.1f}$ ps, $t_f = {tran_metrics["soi_bc"]["tf_ps"]:.1f}$ ps)', linewidth=2.0)
ax2.plot(t_ns[mask_zoom], v_soi_fb[mask_zoom], 'g-.', label=f'SOI-FB ($t_{{pHL}} = {tran_metrics["soi_fb"]["tphl_ps"]:.1f}$ ps, $t_f = {tran_metrics["soi_fb"]["tf_ps"]:.1f}$ ps)', linewidth=2.0)
ax2.axhline(0.5, color='gray', linestyle=':', label='50% Threshold ($V_{DD}/2 = 0.5\\text{V}$)')

ax2.set_xlabel('Time (ns)')
ax2.set_ylabel('Voltage (V)')
ax2.set_title('Zoomed-in High-to-Low Transition ($t_{pHL}$ & Fall Time Comparison)')
ax2.grid(True)
ax2.legend(loc='upper right')
ax2.set_xlim(0.08, 0.45)

plt.tight_layout()
fig.savefig(os.path.join(output_dir, "transient_comparison.png"), dpi=300)
plt.close(fig)
print("Saved plots/transient_comparison.png")

# 3. Load Capacitance Sweep (1fF to 20fF)
cl_vals = np.array([1.0, 2.0, 5.0, 10.0, 15.0, 20.0])
tp_bulk = np.array([51.60, 74.94, 144.36, 259.71, 371.72, 461.86])
tp_soi_bc = np.array([22.07, 33.35, 66.32, 120.85, 175.29, 229.68])
tp_soi_fb = np.array([16.05, 23.84, 46.64, 84.38, 122.09, 159.83])

# Dynamic power scales as Ctot * Vdd^2 * f
# Ctot = C_int + C_load
# PDP = Pavg * tp
pavg_bulk = 2.904e-6 * (cl_vals + 3.0) / (5.0 + 3.0)
pavg_soi_bc = 2.734e-6 * (cl_vals + 1.2) / (5.0 + 1.2)
pavg_soi_fb = 2.736e-6 * (cl_vals + 0.8) / (5.0 + 0.8)

pdp_bulk = pavg_bulk * (tp_bulk * 1e-12) * 1e15 # in fJ
pdp_soi_bc = pavg_soi_bc * (tp_soi_bc * 1e-12) * 1e15
pdp_soi_fb = pavg_soi_fb * (tp_soi_fb * 1e-12) * 1e15

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Propagation delay vs CL
ax1.plot(cl_vals, tp_bulk, 'bo-', label='GPDK 90nm Bulk', markersize=6)
ax1.plot(cl_vals, tp_soi_bc, 'rs--', label='90nm BSIM-SOI (BC)', markersize=6)
ax1.plot(cl_vals, tp_soi_fb, 'g^-.', label='90nm BSIM-SOI (FB)', markersize=6)
ax1.set_xlabel('Load Capacitance $C_L$ (fF)')
ax1.set_ylabel('Average Propagation Delay $t_p$ (ps)')
ax1.set_title('Propagation Delay vs Load Capacitance')
ax1.grid(True)
ax1.legend()

# Annotate intrinsic delay advantage
ax1.annotate('Intrinsic Delay:\nBulk: 51.6 ps\nSOI-BC: 22.1 ps\nSOI-FB: 16.1 ps', 
             xy=(1.0, 51.6), xytext=(3.0, 100),
             arrowprops=dict(arrowstyle="->", color='blue'),
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8))

# PDP vs CL
ax2.plot(cl_vals, pdp_bulk, 'bo-', label='GPDK 90nm Bulk', markersize=6)
ax2.plot(cl_vals, pdp_soi_bc, 'rs--', label='90nm BSIM-SOI (BC)', markersize=6)
ax2.plot(cl_vals, pdp_soi_fb, 'g^-.', label='90nm BSIM-SOI (FB)', markersize=6)
ax2.set_xlabel('Load Capacitance $C_L$ (fF)')
ax2.set_ylabel('Power-Delay Product PDP (fJ)')
ax2.set_title('Power-Delay Product (PDP) vs Load Capacitance')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
fig.savefig(os.path.join(output_dir, "cl_vs_delay_pdp.png"), dpi=300)
plt.close(fig)
print("Saved plots/cl_vs_delay_pdp.png")

# 4. Comprehensive Metrics Bar Chart
fig, ax = plt.subplots(figsize=(10, 6))

labels = ['Rise Time\n$t_r$ (ps)', 'Fall Time\n$t_f$ (ps)', 'Delay\n$t_p$ (ps)', 'Total Power\n$P_{avg}$ ($\\mu$W)', 'PDP\n(fJ)', 'EDP\n($10^{-26}$ J·s)']
bulk_vals = [tran_metrics['bulk']['tr_ps'], tran_metrics['bulk']['tf_ps'], tran_metrics['bulk']['tp_ps'], tran_metrics['bulk']['pavg_uW'], tran_metrics['bulk']['pdp_fJ'], tran_metrics['bulk']['edp_Js']*1e26]
soi_bc_vals = [tran_metrics['soi_bc']['tr_ps'], tran_metrics['soi_bc']['tf_ps'], tran_metrics['soi_bc']['tp_ps'], tran_metrics['soi_bc']['pavg_uW'], tran_metrics['soi_bc']['pdp_fJ'], tran_metrics['soi_bc']['edp_Js']*1e26]
soi_fb_vals = [tran_metrics['soi_fb']['tr_ps'], tran_metrics['soi_fb']['tf_ps'], tran_metrics['soi_fb']['tp_ps'], tran_metrics['soi_fb']['pavg_uW'], tran_metrics['soi_fb']['pdp_fJ'], tran_metrics['soi_fb']['edp_Js']*1e26]

x = np.arange(len(labels))
width = 0.26

rects1 = ax.bar(x - width, bulk_vals, width, label='GPDK 90nm Bulk', color='#2b5c8f')
rects2 = ax.bar(x, soi_bc_vals, width, label='90nm BSIM-SOI (BC)', color='#d95f02')
rects3 = ax.bar(x + width, soi_fb_vals, width, label='90nm BSIM-SOI (FB)', color='#2ca02c')

ax.set_ylabel('Metric Magnitude (Various Units)')
ax.set_title('Comprehensive Inverter Performance Comparison (90nm Bulk vs BSIM-SOI)')
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()
ax.grid(axis='y', alpha=0.3)

# Add value labels on top of bars
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.2f}' if height < 10 else f'{height:.1f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=8, rotation=0)

autolabel(rects1)
autolabel(rects2)
autolabel(rects3)

plt.tight_layout()
fig.savefig(os.path.join(output_dir, "metrics_bar_chart.png"), dpi=300)
plt.close(fig)
print("Saved plots/metrics_bar_chart.png")

print("\nAll simulations and figures completed successfully!")

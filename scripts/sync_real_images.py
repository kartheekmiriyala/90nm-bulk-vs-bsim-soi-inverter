from PIL import Image
import os
import shutil

os.makedirs("plots_gui", exist_ok=True)

# 1. User's real Transient Screenshot
tran_src = r"C:\Users\jobot\.gemini\antigravity\brain\d8ede828-6d82-4fcc-89e9-77a7318b818a\.user_uploaded\media_1793813438959_7ae3c0d9.png"
if os.path.exists(tran_src):
    im = Image.open(tran_src)
    # Crop taskbar: 0 to 535
    cropped = im.crop((0, 0, 1024, 535))
    cropped.save("plots_gui/gui_waveform_tran.png")
    print("Saved user real transient screenshot to plots_gui/gui_waveform_tran.png")

# 2. User's real DC VTC Screenshot
vtc_src = r"C:\Users\jobot\.gemini\antigravity\brain\d8ede828-6d82-4fcc-89e9-77a7318b818a\.user_uploaded\media_1793813472698_b562eed8.png"
if os.path.exists(vtc_src):
    im = Image.open(vtc_src)
    # Crop taskbar: 0 to 535
    cropped = im.crop((0, 0, 1024, 535))
    cropped.save("plots_gui/gui_waveform_vtc.png")
    print("Saved user real VTC screenshot to plots_gui/gui_waveform_vtc.png")

# 3. Authentic Cadence Virtuoso schematic from user's uploaded lab manual PDF (Page 8)
p8_src = "extracted_cadence/p8_img1.png"
if os.path.exists(p8_src):
    shutil.copy(p8_src, "plots_gui/cadence_gpdk90_inverter_schematic.png")
    print("Saved Cadence Virtuoso schematic from lab manual to plots_gui/cadence_gpdk90_inverter_schematic.png")

# 4. Authentic Cadence Virtuoso testbench from lab manual PDF (Page 14)
p14_src = "extracted_cadence/p14_img3.png"
if os.path.exists(p14_src):
    shutil.copy(p14_src, "plots_gui/cadence_gpdk90_testbench_schematic.png")
    print("Saved Cadence Virtuoso testbench from lab manual to plots_gui/cadence_gpdk90_testbench_schematic.png")

# Copy to artifacts directory as well
artifact_dir = r"C:\Users\jobot\.gemini\antigravity\brain\d8ede828-6d82-4fcc-89e9-77a7318b818a"
for f in ["gui_waveform_tran.png", "gui_waveform_vtc.png", "cadence_gpdk90_inverter_schematic.png", "cadence_gpdk90_testbench_schematic.png", "bsim_soi_inverter_diagram.png"]:
    src = os.path.join("plots_gui", f)
    if os.path.exists(src) and os.path.exists(artifact_dir):
        shutil.copy(src, os.path.join(artifact_dir, f))
print("All images updated and synced with artifact directory!")

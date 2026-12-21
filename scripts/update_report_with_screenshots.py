import os
import sys
import shutil

def update_screenshots():
    """
    Checks for user-provided real screenshots and replaces the plot files
    before rebuilding the PDF and Word reports.
    
    Supported user filenames in the project directory:
      - my_schematic_bulk.png  -> plots_gui/gui_schematic_bulk.png
      - my_schematic_soi.png   -> plots_gui/gui_schematic_soi.png
      - my_transient.png       -> plots_gui/gui_waveform_tran.png
      - my_vtc.png             -> plots_gui/gui_waveform_vtc.png
    """
    os.makedirs("plots_gui", exist_ok=True)
    mapping = {
        "my_schematic_bulk.png": "plots_gui/gui_schematic_bulk.png",
        "my_schematic_soi.png": "plots_gui/gui_schematic_soi.png",
        "my_transient.png": "plots_gui/gui_waveform_tran.png",
        "my_vtc.png": "plots_gui/gui_waveform_vtc.png",
    }
    
    updated = False
    for user_file, target in mapping.items():
        if os.path.exists(user_file):
            shutil.copy(user_file, target)
            print(f"[OK] Replaced {target} with your screenshot: {user_file}")
            updated = True
        else:
            print(f"[INFO] {user_file} not found yet (keeping current image).")
            
    print("\nRebuilding PDF and Word reports...")
    os.system('python generate_pdf_report.py "Kartheek Miriyala" "EC23I2006"')
    os.system('python build_word_report.py')
    print("\nDone! Updated reports saved with your screenshots.")

if __name__ == "__main__":
    update_screenshots()

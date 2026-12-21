import os
import sys
import subprocess
import py7zr

def extract_ngspice():
    archive = "ngspice-47_64.7z"
    print(f"Extracting {archive} using py7zr...")
    with py7zr.SevenZipFile(archive, mode='r') as z:
        z.extractall()
    print("Extraction complete!")
    
    # Check for executable
    possible_bins = [
        "Spice64/bin/ngspice_con.exe",
        "Spice64/bin/ngspice.exe"
    ]
    for b in possible_bins:
        if os.path.exists(b):
            print(f"Found ngspice executable: {b}")
            return os.path.abspath(b)
            
    for root, dirs, files in os.walk("."):
        for f in files:
            if f.lower() in ["ngspice_con.exe", "ngspice.exe"]:
                p = os.path.join(root, f)
                print(f"Found ngspice at: {p}")
                return os.path.abspath(p)
                
    return None

if __name__ == "__main__":
    exe = extract_ngspice()
    if exe:
        res = subprocess.run([exe, "--version"], capture_output=True, text=True)
        print("Version output:\n", res.stdout)
    else:
        print("Could not find extracted ngspice executable.")

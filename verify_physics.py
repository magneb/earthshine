import sys
import logging
from app.pipeline.physics.core import process_h5

# Configure logging
logging.basicConfig(level=logging.INFO)

def verify(file_path):
    print(f"Verifying physics on {file_path}...")
    try:
        result = process_h5(file_path)
        
        print(f"\n--- Verification Results for {file_path} ---")
        print(f"Method: {result.get('method', 'Unknown')}")
        print(f"Absorbed Energy: {result['absorbed_energy']} PW")
        print(f"Global Albedo:   {result['albedo']}")
        
        if 'band_energies' in result:
            print("\n--- Band Energies (PW) ---")
            # Sort by wavelength
            sorted_bands = sorted(result['band_energies'].items())
            for band, energy in sorted_bands:
                print(f"Band {band}nm: {energy} PW")
        
        # Basic sanity checks
        if not (0.0 <= result['albedo'] <= 1.0):
            print("FAIL: Albedo out of range [0, 1]")
        elif not (100.0 <= result['absorbed_energy'] <= 150.0):
            print(f"WARNING: Absorbed Energy {result['absorbed_energy']} PW is outside typical range (100-150 PW).")
        else:
            print("PASS: Values are within expected physical ranges.")
            
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    target_file = "data/sample.h5"
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    verify(target_file)

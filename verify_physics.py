import sys
import logging
from app.pipeline.physics.core import process_h5

# Configure logging
logging.basicConfig(level=logging.INFO)

def verify(file_path):
    print(f"Verifying physics on {file_path}...")
    try:
        result = process_h5(file_path)
        print("\n--- Results ---")
        print(f"Absorbed Energy: {result['absorbed_energy']} PW")
        print(f"Albedo: {result['albedo']}")
        
        # Basic assertions
        if result['albedo'] < 0.1 or result['albedo'] > 0.5:
            print("WARNING: Albedo seems out of expected range (0.1 - 0.5)")
        else:
            print("SUCCESS: Albedo is in reasonable range.")
            
        if result['absorbed_energy'] < 50 or result['absorbed_energy'] > 200:
             print("WARNING: Absorbed Energy seems out of expected range (50 - 200 PW)")
        else:
             print("SUCCESS: Absorbed Energy is in reasonable range.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_physics.py <file_path>")
        sys.exit(1)
    verify(sys.argv[1])

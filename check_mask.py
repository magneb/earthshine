import h5py
import sys
import numpy as np

def check_mask(file_path):
    try:
        with h5py.File(file_path, 'r') as f:
            # Mask is in Band443nm
            mask_path = 'Band443nm/Geolocation/Earth/Mask'
            if mask_path in f:
                mask = f[mask_path][:]
                unique_values = np.unique(mask)
                print(f"Mask Unique Values: {unique_values}")
                print(f"Mask Shape: {mask.shape}")
            else:
                print(f"Mask not found at {mask_path}")
                
            # Check if it exists in 551nm
            mask_path_551 = 'Band551nm/Geolocation/Earth/Mask'
            if mask_path_551 in f:
                print(f"Mask FOUND at {mask_path_551}")
            else:
                print(f"Mask NOT found at {mask_path_551}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_mask.py <file_path>")
        sys.exit(1)
    check_mask(sys.argv[1])

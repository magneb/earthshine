import h5py
import sys
import numpy as np

def analyze_h5(file_path):
    with h5py.File(file_path, 'r') as f:
        print(f"# H5 Analysis: {file_path}\n")
        
        # Global Attributes
        print("## Global Attributes")
        for k, v in f.attrs.items():
            val = v
            if isinstance(v, bytes):
                val = v.decode('utf-8')
            elif isinstance(v, np.ndarray) and v.size == 1:
                val = v[0]
            print(f"- **{k}**: `{val}`")
        print("\n")

        # Bands
        print("## Bands")
        bands = [k for k in f.keys() if k.startswith('Band')]
        for band in sorted(bands):
            grp = f[band]
            print(f"### {band}")
            
            # Image Stats
            if 'Image' in grp:
                img = grp['Image']
                print(f"- **Image Shape**: `{img.shape}`")
                if 'units' in img.attrs:
                    print(f"- **Units**: `{img.attrs['units'].decode('utf-8')}`")
                if 'exposure_actual' in img.attrs:
                     print(f"- **Exposure**: `{img.attrs['exposure_actual'][0]}` ms")
            
            # Check for calibration keywords in attributes
            print("- **Key Attributes**:")
            for k, v in grp.attrs.items():
                if any(x in k.lower() for x in ['calib', 'coeff', 'factor', 'gain', 'bias', 'solar']):
                     print(f"    - {k}: {v}")
            
            # Geolocation
            if 'Geolocation' in grp:
                geo = grp['Geolocation']
                print("- **Geolocation Available**: Yes")
                if 'Earth' in geo:
                    earth = geo['Earth']
                    if 'SunAngleZenith' in earth:
                        print("- **SunAngleZenith Available**: Yes")

            print("\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_h5_metadata.py <file_path>")
        sys.exit(1)
    analyze_h5(sys.argv[1])

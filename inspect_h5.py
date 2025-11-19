import h5py
import sys

def print_structure(name, obj):
    print(name)
    if isinstance(obj, h5py.Dataset):
        print(f"  Shape: {obj.shape}")
        print(f"  Type: {obj.dtype}")
    
    # Print attributes if any
    if obj.attrs:
        print(f"  Attributes: {list(obj.attrs.keys())}")
        for k, v in obj.attrs.items():
            print(f"    {k}: {v}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python inspect_h5.py <file_path>")
        sys.exit(1)

    file_path = sys.argv[1]
    try:
        with h5py.File(file_path, 'r') as f:
            print(f"Inspecting {file_path}...")
            f.visititems(print_structure)
    except Exception as e:
        print(f"Error: {e}")

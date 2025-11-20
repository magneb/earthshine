import pandas as pd
import sys

def inspect_xls(file_path):
    try:
        # Read the Excel file
        # header=0 implies the first row is the header
        df = pd.read_excel(file_path)
        print(f"--- Inspecting {file_path} ---")
        print(f"Columns: {df.columns.tolist()}")
        print("\nFirst 10 rows:")
        print(df.head(10))
        
        # Check for relevant columns (Wavelength, Irradiance)
        # Usually E-490 has wavelength in microns or nm, and Irradiance in W/m2/nm or similar
        print("\nSummary Stats:")
        print(df.describe())
        
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python inspect_xls.py <file_path>")
        sys.exit(1)
    inspect_xls(sys.argv[1])

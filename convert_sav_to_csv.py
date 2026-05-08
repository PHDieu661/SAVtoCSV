import os
import pyreadstat
import pandas as pd
from pathlib import Path

# Define the root directory
root_dir = r'f:\Users\Admin\Downloads\MICS'

def convert_sav_files(directory):
    """
    Recursively find and convert all SAV files to CSV in the given directory.
    """
    sav_files = list(Path(directory).rglob('*.sav'))
    
    if not sav_files:
        print(f"No SAV files found in {directory}")
        return
    
    print(f"Found {len(sav_files)} SAV file(s) to convert.\n")
    successful = 0
    failed = 0
    
    for sav_file in sav_files:
        try:
            # Read the SAV file
            df, meta = pyreadstat.read_sav(str(sav_file))
            
            # Convert to pandas DataFrame if needed
            if not isinstance(df, pd.DataFrame):
                df = pd.DataFrame(df)
            
            # Create CSV filename (same name, different extension)
            csv_file = sav_file.with_suffix('.csv')
            
            # Write to CSV
            df.to_csv(csv_file, index=False)
            
            print(f"✓ Converted: {sav_file.name} → {csv_file.name}")
            print(f"  Location: {csv_file}")
            print(f"  Rows: {len(df)}, Columns: {len(df.columns)}\n")
            successful += 1
            
        except Exception as e:
            print(f"✗ Error converting {sav_file.name}: {str(e)}\n")
            failed += 1

if __name__ == '__main__':
    print("=" * 60)
    print("SAV to CSV Converter")
    print("=" * 60 + "\n")
    
    convert_sav_files(root_dir)
    
    print("=" * 60)
    print(f"Conversion complete!")
    print("=" * 60)

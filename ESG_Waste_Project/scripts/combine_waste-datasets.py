import os
import glob
import pandas as pd

# === Correct folder setup for your structure ===
base_folder = os.path.dirname(__file__)  # points to 'scripts' folder
project_folder = os.path.dirname(base_folder)  # goes up to 'ESG_Waste_Project'
raw_folder = os.path.join(project_folder, "raw_data")
output_folder = os.path.join(project_folder, "processed_data")
output_csv = os.path.join(output_folder, "UK_Waste_Combined_2005_2023.csv")

print(f"🔍 Looking for Excel files in:\n{raw_folder}\n")

# === Step 1: Find all Excel files ===
excel_files = glob.glob(os.path.join(raw_folder, "*.xls*"))
print(f"Found {len(excel_files)} Excel files to combine.\n")

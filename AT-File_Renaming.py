import csv
from pathlib import Path

# Write a python script that will loop over each file
students_dir = Path("Students/Students")

# Loop over all CSV files in the folder.
for csv_path in students_dir.glob("*.csv"):
    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        # Read the contents of the file to parse the values
        reader = csv.reader(f)
        row = next(reader, None)

    if not row or len(row) < 3:
        print(f"Skipping {csv_path.name}")
        continue

# We're dealing with CSV data. So, how could you best deal with comma separated values? Do you manually parse them? Look for a CSV module?
    student_id = row[0].strip()
    student_name = "".join(row[1].split())
    student_age = row[2].strip()

    # Rename each file with the details of the record
    # Use this format, replacing each part with the data from the file Name_ID_AGE.csv
    # Example data from 1.csv is (10, Paul Fox, 25, 4.0) => PaulFox_10_25.csv
    new_name = f"{student_name}_{student_id}_{student_age}.csv"
    new_path = students_dir / new_name

    if new_path == csv_path:
        continue
# You might have to reach back to some things we covered earlier in this class like the OS package, or look into other python features to complete the task. There isn't a 100% right way to do this, but you must accomplish the task correctly.
    if new_path.exists():
        print(f"skipping {csv_path.name}: already exists ({new_name})")
        continue

    csv_path.rename(new_path)
    print(f"Renamed {csv_path.name} to {new_name}")
from pathlib import Path
import shutil
import json
import csv
import time
from datetime import datetime

# === Student Information ===
student_id = "tupm-25-0963"
student_name = "Alexandra Almario"

documents_path = Path.home() / "OneDrive" / "Documents" / "Activity_5_Almario"
documents_path.mkdir(parents=True, exist_ok=True)

print("Saving files to:", documents_path.resolve())

# === CHECKPOINT 1 START ===
# === Activity 1: Create and Write to a File ===
file_path = documents_path / f"intro_{student_id}.txt"
file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")
print(f"File created and text written at: {file_path}")

# === Activity 2: Read File Content ===
content = file_path.read_text()
print("File content:\n", content)

# === Activity 3: Append to a File ===
with file_path.open("a") as f:
    f.write("\nThis is a new line.")
print(f"Line appended to: {file_path}")

# === Activity 4: Write Multiple Lines ===
lines_file = documents_path / f"lines_{student_id}.txt"
lines = ["Line 1", "Line 2", "Line 3"]
with lines_file.open("w") as f:
    f.write("\n".join(lines))
print(f"Multiple lines written to: {lines_file}")

# === Activity 5: Read File Line by Line ===
with lines_file.open("r") as f:
    for line in f:
        print(line.strip())
# === CHECKPOINT 1 END ===


# === CHECKPOINT 2 START ===
# === Activity 6: Count Words in File ===
text = lines_file.read_text()
word_count = len(text.split())
print(f"{student_name} (ID: {student_id}) - Word count in file '{lines_file.name}': {word_count}")

# === Activity 7: Copy File ===
dst = documents_path / f"intro_copy_{student_id}.txt"
shutil.copy(file_path, dst)
print(f"File copied successfully from {file_path.name} to {dst.name}.")

# === Activity 8: Rename File ===
new_file = documents_path / f"intro_renamed_{student_id}.txt"
dst.rename(new_file)
print(f"File renamed successfully from {dst.name} to {new_file.name}.")

# === Activity 9: Delete File ===
if new_file.exists():
    new_file.unlink()
    print(f"File deleted successfully from: {new_file}")
else:
    print(f"No file found to delete at: {new_file}")

# === Activity 10: Create Directory ===
new_dir = documents_path / f"data_{student_id}"
new_dir.mkdir(parents=True, exist_ok=True)
print(f"Subdirectory created at: {new_dir}")
# === CHECKPOINT 2 END ===


# === CHECKPOINT 3 START ===
# === Activity 11: Write JSON File ===
data = {"name": student_name, "age": 21, "course": "Python Programming"}
json_file = new_dir / f"student_{student_id}.json"
with json_file.open("w") as f:
    json.dump(data, f, indent=4)
print(f"JSON file written at: {json_file}")

# === Activity 12: Read JSON File ===
with json_file.open("r") as f:
    data = json.load(f)
print(data)

# === Activity 13: Write CSV File ===
csv_file = documents_path / f"students_{student_id}.csv"
rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]
with csv_file.open("w", newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)
print(f"CSV file created at: {csv_file}")

# === Activity 14: Read CSV File ===
with csv_file.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
# === CHECKPOINT 3 END ===


# === CHECKPOINT 4 START ===
# === Activity 15: File Not Found Handling ===
try:
    missing_file = documents_path / "nonexistent.txt"
    missing_file.read_text()
except FileNotFoundError:
    print("Error: File does not exist.")

# === Activity 16: File Metadata ===
stat = file_path.stat()
print(f"File size: {stat.st_size} bytes")
print(f"Last modified: {time.ctime(stat.st_mtime)}")

# === Activity 17: Reformat File Content ===
with lines_file.open("r") as f:
    content = f.readlines()
with lines_file.open("w") as f:
    for i, line in enumerate(content, 1):
        f.write(f"{i}. {line.strip().upper()}\n")

# === Activity 18: Reverse File Content ===
with lines_file.open("r") as f:
    content = f.readlines()
with lines_file.open("w") as f:
    for line in reversed(content):
        f.write(line)

# === Activity 19: Merge Files ===
merged_file = documents_path / f"merged_{student_id}.txt"
with merged_file.open("w") as f:
    f.write(file_path.read_text() + "\n" + lines_file.read_text())
print(f"Files merged successfully for Student ID: {student_id}")
# === CHECKPOINT 4 END ===


# === CHECKPOINT 5 START ===
# === Additional Exercise 1: Robust Error Handling ===
try:
    bad_file = documents_path / "does_not_exist.txt"
    bad_file.read_text()
except FileNotFoundError:
    print("Error: File does not exist.")

# === Additional Exercise 2: Timestamped Backup ===
backup_dir = documents_path / "backup"
backup_dir.mkdir(exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_file = backup_dir / f"intro_{student_id}_backup_{timestamp}.txt"
shutil.copy(file_path, backup_file)
print(f"Backup created at: {backup_file}")

# === Additional Exercise 3: Input Validation ===
filename = input("Enter a filename: ")
if not filename.endswith(".txt"):
    print("Warning: Filename should end with .txt")
filename = filename if filename.endswith(".txt") else filename + ".txt"
report_file = documents_path / filename
report_file.write_text("This is a validated report.")
print(f"Report file created at: {report_file}")

# === Additional Exercise 4: Safe File Type Detection ===
data_file = documents_path / "data.txt"
data_file.write_text("Sample data for testing.")
print(f"Data file created at: {data_file}")
# === CHECKPOINT 5 END ===

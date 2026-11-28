import hashlib
import json
from pathlib import Path

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()

def create_baseline(folder):
    baseline = {}

    for file_path in folder.iterdir():
        if file_path.is_file():
            baseline[file_path.name] = calculate_hash(file_path)

    return baseline

def save_baseline(baseline, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

def verify_files(folder, baseline):
    current_files = {
        file_path.name: file_path
        for file_path in folder.iterdir()
        if file_path.is_file()
    }

    for filename, expected_hash in baseline.items():
        if filename not in current_files:
            print(f"[MISSING] {filename}")
            continue

        actual_hash = calculate_hash(current_files[filename])

        if actual_hash == expected_hash:
            print(f"[OK] {filename}")
        else:
            print(f"[MODIFIED] {filename}")

    for filename in current_files:
        if filename not in baseline:
            print(f"[NEW FILE] {filename}")

def main():
    folder = Path("sample_files")
    baseline_file = Path("baseline.json")

    if not folder.exists():
        print("Sample folder not found")
        return

    if baseline_file.exists():
        with open(baseline_file, "r", encoding="utf-8") as file:
            baseline = json.load(file)

        print("Verifying file integrity...")
        verify_files(folder, baseline)

    else:
        baseline = create_baseline(folder)
        save_baseline(baseline, baseline_file)

        print("Baseline created successfully.")
        print("Run the program again to verify files.")


if __name__ == "__main__":
    main()            
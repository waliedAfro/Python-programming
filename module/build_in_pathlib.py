"""
pathlib Module (Modern Path Handling)
Introduced in Python 3.4, pathlib offers an object-oriented alternative to os.path.
"""

from pathlib import Path

# Define a path object
base_path = Path.cwd() / "data" / "logs"

# Create directories including parents
base_path.mkdir(parents=True, exist_ok=True)

# Write and read files directly from Path objects
log_file = base_path / "app.log"
log_file.write_text("System check passed.")

print(base_path)
# Inspect file properties
if log_file.exists():
    print(f"File size: {log_file.stat().st_size} bytes")
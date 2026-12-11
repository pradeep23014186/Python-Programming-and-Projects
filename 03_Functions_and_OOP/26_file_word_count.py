from pathlib import Path

path = Path("sample.txt")
path.write_text("Python is useful for automation and application development.\n")
content = path.read_text()
print("Words:", len(content.split()))

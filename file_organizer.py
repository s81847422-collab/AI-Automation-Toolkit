from pathlib import Path
import shutil

folder = Path(input("Enter folder path: "))

if folder.is_dir():
    for file in folder.iterdir():
        if file.is_file():
            extension = file.suffix.lower().strip(".") or "other"
            destination = folder / extension
            destination.mkdir(exist_ok=True)

            target = destination / file.name
            if not target.exists():
                shutil.move(str(file), str(target))

    print("Files organized successfully!")
else:
    print("Invalid folder path.")

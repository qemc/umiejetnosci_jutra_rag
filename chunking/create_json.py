import sys
from pathlib import Path
import re
import json
import os
from dotenv import load_dotenv

dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=dotenv_path)


PATH_JSON = Path(os.getenv('PATH_JSON'))
PATH_RAW = Path(os.getenv('PATH_RAW'))
SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)


def remove_timestamps_where_not_needed(text: str):
    pattern = re.compile(r'(\d{2}:\d{2})')
    def keep_or_remove(match):

        start = match.start()
        i = start - 1        
        while i >= 0 and text[i].isspace():
            i-=1

        if (i >= 0 and text[i] in ".?!") or i == -1:
            return match.group(0)
        return ""

    return pattern.sub(keep_or_remove, text)

def clear_title_from_filename(filename: str):

    stem, ext = Path(filename).stem, Path(filename).suffix

    stem = re.sub(r"^\d{2}_", "", stem)
    stem = re.sub(r"_[A-Za-z0-9_-]{8,}$", "", stem)

    return stem + ext

def raw_to_json(root: Path, destination: Path):

    for file in root.rglob('*.txt'):
        
        file_path = file.relative_to(root)
        folders = list(file_path.parts)

        if len(folders) < 3:
            print(f'⚠️ Skipping file with unexpected path depth: {file}')
            continue

        week = folders[0]
        lesson = folders[1]
        video_name = clear_title_from_filename(folders[-1])
        new_filename = folders[-1].replace('.txt', '.json')

        text = remove_timestamps_where_not_needed(file.read_text(encoding="utf-8").strip())

        data = {
            'week': week,
            'lesson': lesson,
            'video_name': video_name,
            'file_name': new_filename,
            'text': text.strip()
        }

        out_path = destination / week / lesson
        out_path.mkdir(parents=True, exist_ok=True)

        with open(out_path / new_filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"✅ Processed: {file_path} → {out_path / new_filename}")


def main():
    pass

if __name__ == "__main__":
    main()
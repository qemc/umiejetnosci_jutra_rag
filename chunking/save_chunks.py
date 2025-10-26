from __future__ import annotations
import sys
sys.path.append('/Users/qemc/Documents/Code/qdrant_db')

from semantic_chunking import create_semantic_chunks

from openai import OpenAI
from dataclasses import dataclass
from typing import List, Sequence, Dict, Any
import numpy as np
import sys
import re
import json
from pathlib import Path
import os
from dotenv import load_dotenv


dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

PATH_JSON = Path(os.getenv('PATH_JSON'))
PATH_SEM = Path(os.getenv('PATH_SEM'))



@dataclass
class Segment:
    start: float
    end: float
    text: str


TIMESTAMP_PATTERN = re.compile(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*(.*)$")

def time_str_to_seconds(timestamp: str) -> float:
    """Converts a timestamp string (MM:SS or HH:MM:SS) to seconds."""
    parts = timestamp.strip().split(":")
    if len(parts) == 2:
        hours = 0
        minutes, seconds = parts
    elif len(parts) == 3:
        hours, minutes, seconds = parts
    else:
        raise ValueError(f"Unexpected timestamp format: {timestamp}")
    try:
        hours_i = int(hours)
        minutes_i = int(minutes)
        seconds_f = float(seconds.replace(",", "."))
    except ValueError as exc:
        raise ValueError(f"Unable to parse timestamp: {timestamp}") from exc
    return hours_i * 3600 + minutes_i * 60 + seconds_f



def parse_segments_from_json(
    json_data: Dict[str, Any],
    default_segment_duration: int = 5
) -> List[Segment]:
    """
    Parsuje pole 'text' z JSON, łączy tekst wieloliniowy należący
    do jednego znacznika czasu i filtruje segmenty,
    które mają 3 słowa lub mniej.
    """
    segments: List[Segment] = []
    raw_text = json_data.get("text", "")
    
    current_timestamp: float | None = None
    current_lines: List[str] = []

    # Funkcja pomocnicza do liczenia słów
    def count_words(line: str) -> int:
        # Dzieli tekst po spacjach i liczy elementy
        return len(line.split())

    for line in raw_text.splitlines():
        match = TIMESTAMP_PATTERN.match(line)
        if match:
            # 1. Znaleziono nowy znacznik czasu. Przetwórz poprzedni bufor.
            if current_timestamp is not None and current_lines:
                # Połącz wszystkie linie z bufora w jeden tekst
                full_text = " ".join(current_lines).strip()
                
                # 2. ZASTOSUJ FILTR: Sprawdź liczbę słów
                if count_words(full_text) > 3:
                    segments.append(
                        Segment(
                            start=current_timestamp,
                            end=0.0,  # Ustalimy 'end' później
                            text=full_text,
                        )
                    )
                # else:
                #    Opcjonalnie: print(f"Pominięto (<= 3 słowa): '{full_text}'")

            # 3. Rozpocznij nowy blok segmentu
            ts_value, content = match.groups()
            content = content.strip()
            try:
                current_timestamp = time_str_to_seconds(ts_value)
                # Rozpocznij nowy bufor z bieżącą linią (jeśli nie jest pusta)
                current_lines = [content] if content else []
            except ValueError as e:
                print(f"Warning: Skipping bad timestamp line: {line}. Error: {e}")
                current_timestamp = None  # Zresetuj w razie błędu
                current_lines = []
        
        else:
            # 4. Brak znacznika czasu. Ta linia należy do poprzedniego segmentu.
            stripped = line.strip()
            if current_timestamp is not None and stripped:
                current_lines.append(stripped)

    # 5. Przetwórz ostatni blok po zakończeniu pętli
    if current_timestamp is not None and current_lines:
        full_text = " ".join(current_lines).strip()
        # Zastosuj filtr również dla ostatniego elementu
        if count_words(full_text) > 3:
            segments.append(
                Segment(
                    start=current_timestamp,
                    end=0.0,
                    text=full_text,
                )
            )

    # 6. Napraw wszystkie czasy 'end' (tak jak wcześniej)
    for idx in range(len(segments) - 1):
        next_start = segments[idx + 1].start
        segments[idx].end = max(segments[idx].start, next_start)

    # 7. Ustaw czas 'end' dla ostatniego segmentu
    if segments:
        last_start = segments[-1].start
        segments[-1].end = last_start + default_segment_duration

    return segments

def load_json_file(file_path: Path) -> Dict[str, Any]:
    """Loads a JSON file from the given path."""
    try:
        with file_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Could not decode JSON from {file_path}. Skipping.", file=sys.stderr)
        print(f"Details: {e}", file=sys.stderr)
        return None
    except IOError as e:
        print(f"Error: Could not read file {file_path}. Skipping.", file=sys.stderr)
        print(f"Details: {e}", file=sys.stderr)
        return None

def create_chunks(
        
        input_path: Path,
        output_path: Path,
):
    
    json_files = list(input_path.rglob("*.json"))

    if not json_files:
        print(f"Warning: No .json files found in {input_path}", file=sys.stderr)
        return

    print(f"Found {len(json_files)} files to process.")

    for file_path in json_files:

        print(f"\n--- Processing: {file_path.relative_to(input_path)} ---")
        
        # 3. Load the source file
        json_data = load_json_file(file_path)
        if json_data is None:
            continue # Skip file if loading failed
        
        week = json_data['week']
        lesson = json_data['lesson']
        video_name = json_data['video_name']


        # 4. Create Segments
        # This is where we call the parser for your specific JSON structure
        try:
            segments = parse_segments_from_json(json_data)
        except Exception as e:
            print(f"Error parsing segments from {file_path}. Skipping. Error: {e}", file=sys.stderr)
            continue

        if not segments:
            print(f"No segments found in {file_path}. Skipping.")
            continue
        
        file_name = f'{video_name}.json'
        destination_path = output_path / week / lesson / file_name
        
        create_semantic_chunks(segments = segments, 
                               video_name = video_name,
                               week = week, 
                               lesson = lesson, 
                               max_duration = 90, 
                               max_gap = 15, 
                               output_path = destination_path)
                            

    print("\n--- All processing complete. ---")



def main():


    create_chunks(PATH_JSON,PATH_SEM)





if __name__ == "__main__":
    main()
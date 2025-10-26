import sys
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from AI_utils.utils import markdown_to_pdf, get_subfolders
from AI_utils.prompts import summarize_text


dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

PATH_SUM = Path(os.getenv('PATH_SUM'))
PATH_JSON = Path(os.getenv('PATH_JSON'))
SYS_PATH = Path(os.getenv('SYS_PATH'))

sys.path.append(SYS_PATH)

def part_prompt(week: str, lesson: str, video_name:str, transcript: str) -> str:

    return f'''
    \n TYDZIEŃ ZAJĘĆ: {week}   
    LEKCJA: {lesson}
    NAZWA VIDEO: {video_name}

    <TRANSKRYPT VIDEO: {video_name}>
    {transcript}
    </TRANSKRYPT VIDEO: {video_name}>
    '''    

def create_summaries(root: Path, destination: Path):

    elements = []
    uj_md = ''
    
    for subfolder in get_subfolders(root):
                
        file_path = subfolder.relative_to(root)
        folders = list(file_path.parts)
        
        week = f'''#{folders[-1]}\n'''

        uj_md = f'{uj_md}\n{week}'

        for subfolder_2 in get_subfolders(subfolder):

            accumulated_transcript = ''
            print(f'processing: {subfolder_2} \n')

            for json_file in subfolder_2.glob("*.json"):
                
                with open(json_file, 'r', encoding='utf-8') as f:

                    data = json.load(f)

                    week = data['week']
                    lesson = data['lesson']
                    video_name = data['video_name']
                    transcript = data['text']

                    accumulated_transcript = f'{accumulated_transcript} \n {part_prompt(week=week, lesson=lesson, transcript=transcript, video_name=video_name)}'

            file_path = subfolder_2.relative_to(root)
            folders = list(file_path.parts)

            title = f'''## {folders[-1]}\n'''
            part = summarize_text(accumulated_transcript)

            uj_md = f'{uj_md}\n{title}'
            uj_md = f'{uj_md}\n{part}'

        element = {
            'week': week[8],
            'text': uj_md
        }  

        uj_md = ''
        elements.append(element)

    elements.sort(key=lambda d: int(d['week']))
    
    final_md = f''

    for x in elements:
        final_md = f'{final_md}\n{x['text']}'

    markdown_to_pdf(final_md,"UJ_notatki_2.pdf")
    with open("UJ_notatki_2.md", "w", encoding="utf-8") as f:
        f.write(final_md)

def main():
    create_summaries(PATH_JSON, PATH_SUM)

if __name__ == "__main__":
    main()
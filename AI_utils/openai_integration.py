from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os


dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

OPENAI_API = os.getenv("OPENAI_API")

client = OpenAI(api_key=OPENAI_API)


def ask_text(
        user_prompt: str,
        system_prompt: str,
        model: str = 'gpt-5-mini',
):
        response = client.responses.create(
            model=model,
            input=[
                    {
                        'role':'system',
                        'content':[
                            {
                                'type': 'input_text',
                                'text': system_prompt
                            }
                        ]
                    },
                    {
                        'role':'user',
                        'content':[
                            {
                                'type': 'input_text',
                                'text': user_prompt
                            }
                        ]
                    }
            ]
        )
    
        output = response.output_text
        return output
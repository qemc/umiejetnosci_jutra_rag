import base64
import mimetypes
from playwright.sync_api import sync_playwright
import markdown
from textwrap import dedent
from pathlib import Path

def transform_to_base64(path: str) -> str:

    mime, _ = mimetypes.guess_type(path)

    if mime is None:
        mime = "image/png"
    try:
        with open(path, 'rb') as f:

            data = f.read()
            if not data:
                raise f"Error in Transform_to_base64_function. file path: {path}"

            b64 = base64.b64encode(data).decode("utf-8")

    except Exception as e:
        raise f"Error in Transform_to_base64_function. file path: {path}"


    return {
        "mime": mime,
        "base64": b64
    }

def markdown_to_pdf(md: str, output_path: str | Path = "test.pdf") -> Path:

    md_text = dedent(f"""\
                        {md}""").strip()
    css = """
        @page { size: A4; margin: 20mm; }
        body {
            font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial,
                        "Noto Sans", "DejaVu Sans", sans-serif;
            line-height: 1.5;
        }
        h1, h2, h3 { margin-top: 1.2em; }
        pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
        pre { padding: .6em; border: 1px solid #ddd; border-radius: 6px; overflow: auto; }
        table { border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: .4em .6em; }
        """

    body_html = markdown.markdown(md_text, extensions=["extra"])
    html = f"""<!doctype html>
        <html lang="pl">
        <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>{css}</style>
        </head>
        <body>{body_html}</body>
        </html>
        """

    output_path = Path(output_path).expanduser().resolve()

    with sync_playwright() as p:
        browser = p.chromium.launch()  
        page = browser.new_page()
        page.set_content(html, wait_until="networkidle")
        page.emulate_media(media="screen")
        page.pdf(
            path=str(output_path),
            format="A4",
            print_background=True,
            margin={"top": "20mm", "right": "20mm", "bottom": "20mm", "left": "20mm"},
        )

        browser.close()
    return output_path

def get_subfolders(path: Path ):

    subfolders = [p for p in path.iterdir() if p.is_dir()]
    return subfolders
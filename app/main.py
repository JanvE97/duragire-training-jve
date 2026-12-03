import html
from pathlib import Path

from app.message import WELCOME_MESSAGE

APP_DIR = Path(__file__).parent
MESSAGES_DIR = APP_DIR / "messages"  # one .txt file per trainee
TEMPLATE = (APP_DIR / "index.html").read_text(encoding="utf-8")


def read_messages():
    """Read every .txt file in app/messages/ and return a list of (name, message) pairs."""
    messages = []

    for file in sorted(MESSAGES_DIR.glob("*.txt")):
        name = file.stem  # "jan.txt" -> "jan"
        message = file.read_text(encoding="utf-8").strip()
        messages.append((name, message))

    return messages


def build_page():
    """Fill the HTML template with the welcome title and the list of messages."""
    # html.escape() makes sure text like "<script>" is shown as text, not run as code.
    welcome = html.escape(WELCOME_MESSAGE)

    list_items = ""
    for name, message in read_messages():
        list_items += f"<li><b>{html.escape(name)}</b>: {html.escape(message)}</li>\n"

    page = TEMPLATE.replace("{{ welcome }}", welcome)
    page = page.replace("{{ messages }}", list_items)
    return page


async def app(scope, receive, send):
    """A bare ASGI app: no framework, just what uvicorn needs."""
    if scope["type"] != "http":
        return

    page = build_page()

    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [(b"content-type", b"text/html; charset=utf-8")],
    })
    await send({"type": "http.response.body", "body": page.encode("utf-8")})

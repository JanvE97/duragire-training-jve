from pathlib import Path

from app.message import WELCOME_MESSAGE

TEMPLATE = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")


async def app(scope, receive, send):
    """A bare ASGI app: no framework, just what uvicorn needs."""
    if scope["type"] != "http":
        return
    body = TEMPLATE.replace("{{ message }}", WELCOME_MESSAGE).encode("utf-8")
    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [(b"content-type", b"text/html; charset=utf-8")],
    })
    await send({"type": "http.response.body", "body": body})

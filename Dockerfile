FROM python:3.13-slim

WORKDIR /srv

# Install dependencies first: this layer only changes when pyproject.toml changes
COPY pyproject.toml .
RUN --mount=from=ghcr.io/astral-sh/uv:latest,source=/uv,target=/bin/uv \
    uv pip install --system --no-cache -r pyproject.toml

# App code last: this is the ONLY layer that changes when a trainee edits message.py
COPY app/ ./app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

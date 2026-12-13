FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock README.md ./
COPY src/ ./src/

RUN pdm install --prod --no-editable && pip --python .venv/bin/python install --no-cache-dir "psycopg[binary]"

EXPOSE 8080

CMD [".venv/bin/python", "-m", "user_backend"]

FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install -e .

COPY server.py .
COPY templates/ templates/

EXPOSE 8000

ENV MCP_TRANSPORT=sse

CMD ["python", "server.py"]

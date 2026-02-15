FROM python:3.12-slim
WORKDIR /app
RUN pip install uv
COPY pyproject.toml .
RUN uv pip install --system -e .
COPY . .
CMD ["celery", "-A", "src.processing_service.main", "worker", "--queues=post_process"]

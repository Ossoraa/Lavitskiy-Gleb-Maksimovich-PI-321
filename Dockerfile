FROM python:3.13-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY Python/lab01.py Python/lab03.py ./
COPY docker_demo.py ./
USER 10001:10001
CMD ["python", "docker_demo.py"]

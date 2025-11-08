FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev curl netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*

COPY compose/docker/requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt

COPY . .

ENV GUNICORN_WORKERS=3
ENV GUNICORN_TIMEOUT=60
ENV WEB_PORT=8000

COPY scripts /scripts
RUN chmod +x /scripts/*.sh

EXPOSE 8000

CMD ["/bin/sh", "-c", "/scripts/wait_for_services.sh && /scripts/migrate_collectstatic.sh && gunicorn config.wsgi:application --bind 0.0.0.0:${WEB_PORT} --workers ${GUNICORN_WORKERS} --timeout ${GUNICORN_TIMEOUT}"]

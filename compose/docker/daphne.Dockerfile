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

ENV ASGI_PORT=8001

COPY scripts /scripts
RUN chmod +x /scripts/*.sh

EXPOSE 8001

CMD ["/bin/sh", "-c", "/scripts/wait_for_services.sh && daphne -b 0.0.0.0 -p ${ASGI_PORT} config.asgi:application"]

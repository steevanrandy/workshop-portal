FROM caddy:2 AS web
FROM python:3.14-slim
WORKDIR /app
COPY --from=web /usr/bin/caddy /usr/bin/caddy
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV DJANGO_SETTINGS_MODULE=workshop_portal.production
CMD ["sh", "-ec", "mkdir -p /data/media && python manage.py migrate --noinput && python manage.py collectstatic --noinput && { gunicorn workshop_portal.wsgi:application --bind 127.0.0.1:8001 & exec caddy run --config /app/Caddyfile --adapter caddyfile; }"]

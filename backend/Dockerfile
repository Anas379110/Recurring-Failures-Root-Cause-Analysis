FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["sh","-c","python manage.py migrate --noinput && python manage.py ensure_admin && python manage.py seed_data && gunicorn config.wsgi --bind 0.0.0.0:${PORT:-8000}"]

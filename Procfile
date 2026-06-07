web: gunicorn config.wsgi:application --workers ${WEB_CONCURRENCY:-3} --threads 2 --timeout 60 --access-logfile - --error-logfile -
release: python manage.py migrate --noinput

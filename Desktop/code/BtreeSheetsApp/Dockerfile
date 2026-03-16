FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry install

CMD gunicorn config.wsgi:application --bind 0.0.0.0:8000
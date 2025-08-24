FROM python:3.12

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml /app/
COPY poetry.lock /app/

RUN pip install --no-cache-dir poetry

RUN poetry config virtualenvs.in-project false
RUN poetry config virtualenvs.create false
RUN poetry install --without dev

COPY . /app

EXPOSE 7000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7000", "--reload"]

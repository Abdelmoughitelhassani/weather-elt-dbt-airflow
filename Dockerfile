FROM apache/airflow:3.1.0

USER root
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

USER airflow

RUN pip install --no-cache-dir \
    # requests==2.31.0 \
    # psycopg2-binary==2.9.9
    psycopg==3.2.10\
    psycopg-binary==3.2.10\
    psycopg2-binary==2.9.11\
    requests==2.32.5
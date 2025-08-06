FROM python:3.11-slim

# Empêche la création de fichiers pyc, log stdout immédiat
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app/backend

# Dépendances système pour psycopg2 et autres besoins courants
RUN apt-get update && apt-get install -y netcat-openbsd gcc libpq-dev

# Installation des dépendances Python
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copie tout le projet (et donc manage.py) dans /app
COPY . /app

EXPOSE 8000

# CMD par défaut (sera overridé par docker-compose en dev)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
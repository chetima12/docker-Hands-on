#!/bin/sh
set -e

# Attendre que PostgresSQL soit prêt

echo "Attente de postgresSQL..."
while ! nc -z "$DB_HOST" 5432; do
  sleep 1
done

echo "\nPostgresSQL démarré !"

# Lancer l'application avec gunicorn
exec gunicorn --bind 0.0.0.0:8000 app:app
FROM python:3.9-slim

RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt /list/*
# Setting up the working directory
WORKDIR /app

# copying everything in requirements.txt
COPY requirements.txt .

# Installing all dependencies
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x entrypoint.sh

ENV DB_HOST=db \
    DB_NAME=appdb \
    DB_USER=user

EXPOSE 8000

ENTRYPOINT [ "./entrypoint.sh" ]
# Advanced Flask Application

This project is a Flask-based guestbook application that stores messages in a PostgreSQL database. It has been containerized with Docker and orchestrated with Docker Compose, with an Nginx server in front acting as a reverse proxy and load balancer between two Flask application instances.

## Project Overview

This application allows a user to send messages through a simple web interface. Messages are stored in a PostgreSQL database and displayed on the main page. The architecture is designed to illustrate a modern deployment with service separation, load balancing, and routing through Nginx.

## What I Implemented

- A Flask application exposed on port 8000
- A PostgreSQL database to store messages
- Two Flask instances (`web` and `web2`) behind Nginx
- An Nginx reverse proxy that receives all requests on port 80
- A load balancing mechanism using the `least_conn` algorithm
- Health checks to verify the status of services
- Management of uploaded files through a Docker volume
- A Docker Compose configuration to start the whole system easily

## Project Architecture

```mermaid
flowchart LR
    Client[Client Browser] --> Nginx[Nginx Reverse Proxy
Port 80]
    Nginx --> Web1[Flask App 1
web:8000]
    Nginx --> Web2[Flask App 2
web2:8000]
    Web1 --> DB[(PostgreSQL)]
    Web2 --> DB
    Nginx --> Static[Static Files / uploads]
```

### Concept Used

- Nginx acts as a reverse proxy: it receives client requests and forwards them to the Flask application.
- Nginx also acts as a load balancer: it distributes requests between the two Flask instances (`web` and `web2`) to improve availability and fault tolerance.
- The algorithm used is `least_conn`, which routes traffic to the instance with the fewest active connections.

## Project Structure

```text
.
├── app/
│   ├── app.py
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
└── README.md
```

## Docker Compose Services

### 1. `db`
- PostgreSQL container
- Stores the application data

### 2. `web`
- First Flask instance
- Exposed on port 8000

### 3. `web2`
- Second Flask instance
- Accessible only internally through Nginx

### 4. `nginx`
- Public entry point of the project
- Distributes traffic to `web` and `web2`

## Prerequisites

Before starting the project, make sure you have installed:

- Docker
- Docker Compose
- A terminal capable of running shell commands

## Environment Variables

Create a `.env` file at the project root with values suitable for your environment:

```env
POSTGRES_DB=appdb
POSTGRES_USER=user
DB_PASSWORD=your_password
```

## Starting the Project

To start the application:

```bash
docker compose up --build
```

Then open your browser at:

```text
http://localhost
```

## Stopping the Project

```bash
docker compose down
```

## Troubleshooting

If the application does not start correctly:

- Check that Docker is running
- Verify that the `.env` file exists
- Review the logs with:

```bash
docker compose logs -f
```

## How the Application Works

- The visitor accesses the application through Nginx on port 80
- Nginx decides which Flask instance should receive the request
- The Flask application stores or retrieves messages from PostgreSQL
- The data is then displayed on the guestbook page

## Summary

This project demonstrates a complete architecture based on:
- Docker
- Docker Compose
- Flask
- PostgreSQL
- Nginx
- Reverse proxy
- Load balancing

It is a solid foundation for deploying a modern web application with high availability and traffic distribution.

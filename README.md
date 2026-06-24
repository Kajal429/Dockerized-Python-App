# Dockerized FastAPI Application

## What I Built
A FastAPI app running inside a Docker container.
Learned how to containerize any Python application.

## Problem It Solves
Without Docker, apps break on different machines.
Docker packages the app + dependencies together.
Runs the same everywhere.

## Tech Used
- Python 3.11
- FastAPI
- Docker

## What I Learned
- Writing a Dockerfile from scratch
- docker build — creates an image
- docker run — starts a container
- docker ps — shows running containers
- docker stop — stops a container
- docker exec — enters inside the container
- docker logs — see container output

## How to Run
git clone https://github.com/YOUR_USERNAME/project-01
cd project-01
docker build -t fastapi-app:v1.
docker run -d -p 8000:8000 fastapi-app:v1

## Output
Open http://localhost:8000/docs

# Makefile

# Base uv run command
UV_RUN = uv run manage.py

seed-roles:
	$(UV_RUN) seed_roles

create-superadmin:
	$(UV_RUN) shell < scripts/create_superadmin.py

migrate:
	$(UV_RUN) makemigrations
	$(UV_RUN) migrate

runserver:
	$(UV_RUN) runserver 0.0.0.0:8000

.PHONY: build up down restart logs seed-roles create-superadmin migrate runserver

# Define docker compose path
COMPOSE = docker compose -f docker/docker-compose.yml

# Build the Docker image
build:
	$(COMPOSE) build

# Start services in detached (background) mode
up:
	$(COMPOSE) up -d

# Stop and remove everything (including volumes)
down:
	$(COMPOSE) down --volumes

# Restart all services
restart: down up

# Tail logs from all services
logs:
	$(COMPOSE) logs -f --tail=100


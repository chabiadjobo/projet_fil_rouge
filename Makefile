.PHONY: up down build clean test logs logs-all ps

up:
	docker compose up -d --build --remove-orphans

down:
	docker compose down --remove-orphans

build:
	docker compose build

clean:
	docker compose down --remove-orphans --volumes

test:
	docker compose run --rm api pytest -q

logs:
	docker compose logs -f api

logs-all:
	docker compose logs -f

ps:
	docker compose ps

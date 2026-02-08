# Projet Data Science M2

## Lancement rapide

```bash
cp .env.example .env
make up
test:
	docker compose run --rm api pytest -q

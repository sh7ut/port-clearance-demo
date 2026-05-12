.PHONY: installdeps start-worker start-workers execute

## Install dependencies
installdeps:
	uv sync

## Start a single worker (with file-watch auto-reload)
start-worker:
	uv run python src/dev_worker.py

## Start 3 workers in parallel for horizontal scaling
start-workers:
	uv run python src/discover.py & \
	uv run python src/discover.py & \
	uv run python src/discover.py & \
	wait

## Trigger the port clearance workflow
## Usage: make execute document="data/samples/01_certificate_of_origin.pdf"
execute:
	uv run python src/workflows/start.py $(if $(document),--document '$(document)',)

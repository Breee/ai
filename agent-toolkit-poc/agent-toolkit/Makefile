.PHONY: install preview sync doctor validate revert-preview revert render inventory test
install:
	uniget install agentsync
render:
	python3 scripts/render.py
preview: validate
	python3 scripts/preflight.py
	agentsync apply --dry-run
sync: validate
	python3 scripts/preflight.py
	agentsync apply
doctor:
	bash scripts/doctor.sh
inventory:
	bash scripts/inventory.sh
validate:
	python3 scripts/render.py --check
	python3 scripts/validate.py
	python3 scripts/context-budget.py
	python3 -m unittest discover -s tests
	@for f in scripts/*.sh; do bash -n "$$f" || exit 1; done
test: validate
revert-preview:
	agentsync revert --dry-run
revert:
	agentsync revert

.PHONY: gateway-up gateway-down gateway-probe
gateway-up:
	cd gateway && docker compose up -d
gateway-down:
	cd gateway && docker compose down
gateway-probe:
	python3 gateway/probe.py

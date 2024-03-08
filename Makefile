install:
	python -m pip install -e .

test:
	python -m unittest discover -s tests -v

scan:
	python -m apishield_nexus scan --input examples/sample_assets.json --output reports/latest.json

lint:
	ruff check .

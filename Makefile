.PHONY: test lint eval api

test:
	python -m pytest

lint:
	python -m ruff check src tests scripts

eval:
	python scripts/run_evaluation.py

api:
	uvicorn document_intelligence.api:app --reload

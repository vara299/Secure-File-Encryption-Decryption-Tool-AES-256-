install:
	pip install -r requirements.txt
	pip install -e .[dev]

test:
	pytest

lint:
	# placeholder for linting command (e.g. flake8)
	display "No linter configured"

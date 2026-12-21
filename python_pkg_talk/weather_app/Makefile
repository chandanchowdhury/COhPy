Pipfile.lock: Pipfile
	pipenv install -d

setup: Pipfile.lock

local_check: setup
	pre-commit run --all-files
	pipenv run pylint --errors-only src/

run:
	pipenv run python src/weather.py

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .build

clean_all: clean
	pipenv --rm
	rm Pipfile.lock
	rm -rf .venv

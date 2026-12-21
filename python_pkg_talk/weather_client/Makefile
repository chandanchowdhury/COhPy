Pipfile.lock: Pipfile
	pipenv install -d

setup: Pipfile.lock

local_check: setup
# 	pre-commit run --all-files
	pipenv run pylint --errors-only src/

build_python_package: local_check
	pipenv run python -m build
	pipenv run python -m twine check dist/*

run_pytest:
# 	pipenv run pytest -rP tests/unit
	pipenv run pytest -rP tests/ -k "test_get_forecast"


clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .build
	rm -rf src/*.egg-info
	rm -rf src/weather_client/__pycache__
	rm -rf tests/weather_client/__pycache__

clean_all: clean
	rm -rf dist/
	pipenv --rm
	rm Pipfile.lock
	rm -rf .venv

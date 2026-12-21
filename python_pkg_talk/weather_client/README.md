# National Weather Service

## Commands

```bash
# Install dependencies
make setup

# Lint and format checks
make local_check                    # pre-commit run --all-files + pylint --errors-only

# Run mocked unit tests
# pipenv run pytest -rP -v tests/
make run_pytest

# Read-only integratiion test 

# Build package
make build_python_package           # build wheel + twine check
```


## Architecture

This package is a minimal Python client for the **National Weather Service REST API**.

### Modules

**HTTP/2**: `httpx.Client(http2=True)` is intentional.

**Versioning**: `setuptools-scm` derives package version from git tags. Bump version via `git tag vX.Y.Z`, not by editing files.


## CI/CD

TODO

## References

- https://www.weather.gov/documentation/services-web-api
- https://github.com/WxBDM/nwsapy
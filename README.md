# "Python3 + FastAPI + poetry" sample project

## Requirements

- Python 3.12, or higher
- poetry 2.x

## Core packages

- `fastapi`
- `uvicorn`

## How to install `poetry`?

> Official Guide : https://python-poetry.org/docs/#installing-with-the-official-installer

- Windows (Powershell)

```ps1
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

- Linux, macOS, Windows (WSL)

```sh
curl -sSL https://install.python-poetry.org | python3 -
```

- `poetry` version check

```sh
poetry -V
```

> :warning: Check `PATH` environment if `poetry -V` cannot be found.

## How to start?

```sh
poetry install
poetry run task start
```

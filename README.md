# 14 · Durable delivery

Recover a failed delivery activity. **Passed.** [Demo and acceptance output](EVIDENCE.md)

[Implementation](demo.py) · [Acceptance source](test_demo.py) · [Portfolio](https://ceyit-amine.github.io/Portfolio/#portfolio)

## Architecture

~~~mermaid
flowchart LR
    N0["Workflow"] --> N1["Activity"] --> N2["Retry timer"] --> N3["Receipt"]
~~~

## Installation and usage

Use Python 3.12 or 3.13 with venv and pip. Review requirements.txt and resolved wheels before installation. Use a separate virtual environment in this directory. Python 3.14 compatibility is unverified. Run commands from this folder. In a separate terminal with Temporal CLI, run `temporal server start-dev --ip 127.0.0.1 --db-filename temporal.db --headless`. Keep that terminal open through acceptance and stop it with Ctrl+C afterward. Use an unused local port 7233.

### Windows PowerShell

~~~powershell
# Prepare once
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt

# Demo
.\.venv\Scripts\python.exe demo.py

# Acceptance
.\.venv\Scripts\python.exe -m unittest -v
~~~

### Linux / WSL

~~~bash
# Prepare once
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt

# Demo
.venv/bin/python demo.py

# Acceptance
.venv/bin/python -m unittest -v
~~~


## Lab exercise

Start a private dev server first. Read the retry policy in flow.py, then compare the activity attempt with the result fetched after the worker exits.

**Acceptance goal** — verify attempt three and persisted completion. The execution record contains the commands, terminal output and exit codes.

## What I learned

Workflow history outlives the worker. Activities own failure-prone I/O and Temporal supplies the attempt counter.

## Security and limitations

The retry failures are intentional. A fresh workflow ID isolates each run. Only use a dedicated loopback dev server. Full server crash recovery is outside this exercise.

## Attribution

[temporalio/samples-python](https://github.com/temporalio/samples-python#readme) is the learning reference. This is an independent exercise with original source and fixtures. Upstream content remains under its own terms. See the [implementation reference](https://docs.temporal.io/develop/python/failure-detection).

## Verified Docker commands

Run in this directory using Linux containers. Runtime networking is disabled. The image tag is specific to this test run. Build it before using the homepage command.

~~~sh
docker build -t ep25-check-14:local .
docker run --rm --network none --memory 1g --cpus 2 ep25-check-14:local
docker run --rm --network none --memory 1g --cpus 2 ep25-check-14:local python -m unittest -v
~~~

The container starts and stops its own Temporal dev server. Two intentional timeout errors precede the successful third attempt.

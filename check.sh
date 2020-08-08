#!/bin/bash

uv run ruff format && uv run ruff check && uv run mypy --no-incremental .

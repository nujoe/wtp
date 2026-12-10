#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$project_dir"

exec "$project_dir/.venv/bin/python" -m flask --app app run \
  --debug --no-debugger --host 127.0.0.1 --port "${WTP_PORT:-5050}"

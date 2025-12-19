#!/usr/bin/env bash
set -euo pipefail

# Refresh sdk_module/<module>/py snapshots from the real SDK codebase.
#
# Source of truth (src/ layout):
# - src/itsm_sdk/*
# Supporting folders:
# - tests/*
# - examples/*
# - alembic/*
#
# This keeps sdk_module "code + explanation in same-named folder" up to date.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SDK_MODULE_DIR="${ROOT_DIR}/sdk_module"

echo "Refreshing sdk_module python snapshots..."

mkdir -p "${SDK_MODULE_DIR}"/{foundation,infra,domain,ai,etl,udl,tests,alembic,examples}/py
mkdir -p "${SDK_MODULE_DIR}/tests/py/unit" "${SDK_MODULE_DIR}/tests/py/integration"
mkdir -p "${SDK_MODULE_DIR}/alembic/py/versions"

rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/foundation/" "${SDK_MODULE_DIR}/foundation/py/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/infra/" "${SDK_MODULE_DIR}/infra/py/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/domain/" "${SDK_MODULE_DIR}/domain/py/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/ai/" "${SDK_MODULE_DIR}/ai/py/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/etl/" "${SDK_MODULE_DIR}/etl/py/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/src/itsm_sdk/udl/" "${SDK_MODULE_DIR}/udl/py/" --include='*.py' --exclude='*'

rsync -a --delete "${ROOT_DIR}/tests/unit/" "${SDK_MODULE_DIR}/tests/py/unit/" --include='*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/tests/integration/" "${SDK_MODULE_DIR}/tests/py/integration/" --include='*.py' --exclude='*'

rsync -a --delete "${ROOT_DIR}/alembic/" "${SDK_MODULE_DIR}/alembic/py/" --include='*.py' --include='versions/*.py' --exclude='*'
rsync -a --delete "${ROOT_DIR}/examples/" "${SDK_MODULE_DIR}/examples/py/" --include='*.py' --exclude='*'

echo "Snapshot refresh complete."
echo "Now regenerating line-by-line docs..."
python3 "${SDK_MODULE_DIR}/generate_line_by_line_docs.py" >/dev/null
echo "Done."



#!/usr/bin/env bash
# Roteiro de rollback. Nao foi executado contra um cluster neste ciclo.
set -euo pipefail
echo "helm rollback attend-agent 1"

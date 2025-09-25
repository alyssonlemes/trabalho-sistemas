#!/usr/bin/env bash
set -e

echo "Executando localmente a estimação de Pi com 4 processos e 10^7 pontos..."
python3 ../src/main.py --num_processes 4 --num_points 10000000

echo "Execução local concluída."


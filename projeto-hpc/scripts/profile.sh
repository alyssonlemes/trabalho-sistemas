#!/usr/bin/env bash
set -e

OUTPUT_DIR="../results"
LOG_FILE="$OUTPUT_DIR/performance_log.csv"

mkdir -p $OUTPUT_DIR

# Cabeçalho do arquivo CSV
if [ ! -f "$LOG_FILE" ]; then
    echo "num_points,num_processes,estimated_pi,elapsed_time" > "$LOG_FILE"
fi

NUM_POINTS=100000000 # Um número grande de pontos para testes de performance

# Testar com diferentes números de processos
for NUM_PROCESSES in 1 2 4 8; do
    echo "Rodando com $NUM_POINTS pontos e $NUM_PROCESSES processos..."
    # Executa o main.py e captura a saída
    # A saída do main.py precisa ser parseada para extrair os dados
    python3 ../src/main.py --num_points $NUM_POINTS --num_processes $NUM_PROCESSES | \
    awk -v np=$NUM_POINTS -v nproc=$NUM_PROCESSES 'BEGIN {pi=""; time=""} /Pi estimado:/ {pi=$3} /Tempo de execução:/ {time=$4} END {print np "," nproc "," pi "," time}' >> "$LOG_FILE"
    echo "Dados registrados em $LOG_FILE"
done

echo "Coleta de dados de performance concluída."




echo "Gerando gráficos de performance..."
python3 ../src/analyze_performance.py

echo "Análise de performance concluída."


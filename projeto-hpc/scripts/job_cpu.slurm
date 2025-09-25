#!/bin/bash
#SBATCH --job-name=pi_montecarlo
#SBATCH --output=../results/%x_%j.out
#SBATCH --error=../results/%x_%j.err
#SBATCH --time=00:10:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8 # Ajuste o número de CPUs conforme necessário para o multiprocessing
#SBATCH --mem=8G
# #SBATCH --partition=cpu # ajuste conforme fila/partição disponível no SD

# Carregue os módulos necessários no Santos Dumont
# module load python/3.10 # Exemplo, ajuste para a versão correta do Python no SD

echo "Iniciando estimação de Pi com Monte Carlo em $(date)"

# Execute o script Python. O número de processos é passado como argumento.
# Use o número de cpus-per-task definido no SLURM para o num_processes
python3 ../src/main.py --num_points 100000000 --num_processes $SLURM_CPUS_PER_TASK

echo "Estimação de Pi concluída em $(date)"


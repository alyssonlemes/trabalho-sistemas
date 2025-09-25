# Projeto HPC — Estimação de Pi com Monte Carlo (Python Multiprocessing)

## Visão geral
Este projeto implementa a estimação do valor de Pi utilizando o método de Monte Carlo, paralelizado com o módulo `multiprocessing` do Python. O objetivo é demonstrar o uso de técnicas de computação de alto desempenho para resolver problemas computacionais intensivos, com foco na escalabilidade e análise de performance.

## Requisitos
- Python 3.8+
- Módulos Python: `numpy`, `matplotlib`
- SLURM no cluster (Santos Dumont) para submissão de jobs (opcional, para testes em ambiente HPC)

## Como rodar (local)
```bash
bash scripts/build.sh
bash scripts/run_local.sh
```

## Como rodar (Santos Dumont)
```bash
# Ajuste módulos/ambiente conforme o SD
sbatch scripts/job_cpu.slurm
```

## Estrutura
```
projeto-hpc/
├── README.md
├── env/
│   └── requirements.txt
├── src/
│   ├── main.py
│   └── utils.py
├── data_sample/
├── scripts/
│   ├── build.sh
│   ├── run_local.sh
│   └── job_cpu.slurm
├── results/
└── report/
    └── RELATORIO.pdf
```

## Resultados
Os resultados dos experimentos, incluindo logs, métricas de tempo e gráficos de speedup, serão armazenados na pasta `results/`. O `RELATORIO.pdf` na pasta `report/` conterá a discussão detalhada dos resultados e análises.


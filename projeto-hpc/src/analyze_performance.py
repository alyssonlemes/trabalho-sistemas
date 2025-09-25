import pandas as pd
import matplotlib.pyplot as plt
import os

def analyze_performance(log_file, output_dir):
    df = pd.read_csv(log_file)

    # Calcular speedup
    # Tempo serial (1 processo)
    serial_time = df[df["num_processes"] == 1]["elapsed_time"].iloc[0]
    df["speedup"] = serial_time / df["elapsed_time"]

    # Gerar gráfico de speedup
    plt.figure(figsize=(10, 6))
    plt.plot(df["num_processes"], df["speedup"], marker='o')
    plt.title('Speedup da Estimação de Pi por Monte Carlo')
    plt.xlabel('Número de Processos')
    plt.ylabel('Speedup')
    plt.grid(True)
    plt.xticks(df["num_processes"])
    plt.savefig(os.path.join(output_dir, 'speedup_plot.png'))
    plt.close()

    print(f"Gráfico de speedup salvo em {os.path.join(output_dir, 'speedup_plot.png')}")
    print("Dados de performance:\n", df)

if __name__ == '__main__':
    output_dir = '../results'
    log_file = os.path.join(output_dir, 'performance_log.csv')
    if os.path.exists(log_file):
        analyze_performance(log_file, output_dir)
    else:
        print(f"Arquivo de log não encontrado: {log_file}")



import random
import time
import argparse
from multiprocessing import Pool

def estimate_pi_chunk(num_points_chunk):
    inside_circle = 0
    for _ in range(num_points_chunk):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if x**2 + y**2 <= 1:
            inside_circle += 1
    return inside_circle

def main():
    parser = argparse.ArgumentParser(description='Estimate Pi using Monte Carlo simulation with multiprocessing.')
    parser.add_argument('--num_points', type=int, default=10**7, help='Total number of points to generate.')
    parser.add_argument('--num_processes', type=int, default=4, help='Number of processes to use for parallelization.')
    args = parser.parse_args()

    num_points = args.num_points
    num_processes = args.num_processes

    print(f"Estimando Pi com {num_points} pontos usando {num_processes} processos...")

    points_per_process = [num_points // num_processes] * num_processes
    # Distribute remaining points if num_points is not perfectly divisible
    for i in range(num_points % num_processes):
        points_per_process[i] += 1

    start_time = time.time()

    with Pool(num_processes) as pool:
        results = pool.map(estimate_pi_chunk, points_per_process)

    total_inside_circle = sum(results)
    estimated_pi = 4 * total_inside_circle / num_points

    end_time = time.time()
    elapsed_time = end_time - start_time

    print(f"Pi estimado: {estimated_pi}")
    print(f"Tempo de execução: {elapsed_time:.4f} segundos")
    print(f"Número total de pontos: {num_points}")
    print(f"Número de processos: {num_processes}")

if __name__ == '__main__':
    main()


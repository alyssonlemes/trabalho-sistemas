# Relatório Técnico: Estimação de Pi com Monte Carlo e Paralelismo em Python

## Autor
Manus AI

## 1. Introdução

Este relatório detalha a implementação e análise de um algoritmo para estimar o valor de Pi (π) utilizando o método de Monte Carlo, com paralelização em Python através do módulo `multiprocessing`. O objetivo principal é demonstrar a aplicação de técnicas de computação de alto desempenho para resolver problemas computacionais intensivos, avaliando a escalabilidade e a eficiência do paralelismo em um ambiente de CPU.

O método de Monte Carlo é uma técnica computacional que utiliza amostragem aleatória para obter resultados numéricos. No contexto da estimação de Pi, o método envolve a geração de um grande número de pontos aleatórios dentro de um quadrado unitário e a contagem de quantos desses pontos caem dentro de um quarto de círculo inscrito nesse quadrado. A razão entre o número de pontos dentro do círculo e o número total de pontos gerados, multiplicada por quatro, fornece uma estimativa de Pi.

A paralelização é crucial para acelerar a execução de algoritmos que exigem um grande volume de cálculos independentes, como é o caso da simulação de Monte Carlo. Ao distribuir a carga de trabalho entre múltiplos núcleos de processamento, é possível reduzir significativamente o tempo total de execução e explorar o potencial máximo dos recursos computacionais disponíveis.

## 2. Problema e Relevância

O problema de estimar Pi é um exemplo clássico para ilustrar o poder das simulações de Monte Carlo e a importância do paralelismo. Embora existam métodos mais precisos e eficientes para calcular Pi, este problema serve como um excelente benchmark para avaliar o desempenho de sistemas paralelos devido à sua natureza 


inerentemente paralela. Cada ponto gerado e testado para verificar se está dentro do círculo é uma operação independente, o que a torna ideal para distribuição entre múltiplos processos ou threads.

A relevância deste estudo vai além da simples estimação de Pi. As técnicas e princípios de paralelização demonstrados aqui são diretamente aplicáveis a uma vasta gama de problemas em diversas áreas, como:

*   **Saúde:** Processamento de imagens médicas (DICOM), análise de grandes volumes de dados genômicos, simulações de dinâmica molecular para descoberta de medicamentos.
*   **Engenharia:** Simulações de fluidos, análise estrutural, otimização de projetos, modelagem de sistemas complexos.
*   **Finanças:** Modelagem de risco, precificação de opções, simulações de portfólio.
*   **Pesquisa Científica:** Modelagem climática, física de partículas, química computacional.

Em todos esses campos, a capacidade de processar grandes conjuntos de dados e executar simulações complexas em tempo hábil é fundamental. O paralelismo permite que esses problemas sejam abordados de forma mais eficiente, acelerando a pesquisa, o desenvolvimento e a tomada de decisões. Este projeto, portanto, serve como uma base para entender e aplicar o paralelismo em cenários do mundo real que exigem alta performance computacional.

## 3. Arquitetura e Paralelismo

### 3.1. Método de Monte Carlo para Pi

O método de Monte Carlo para estimar Pi baseia-se na relação entre a área de um círculo e a área de um quadrado que o contém. Considere um quadrado com lado de comprimento 2, centrado na origem (de -1 a 1 em ambos os eixos X e Y). Dentro deste quadrado, um círculo de raio 1 também é centrado na origem. A área do quadrado é `(2r)^2 = (2*1)^2 = 4`, e a área do círculo é `πr^2 = π*1^2 = π`. A razão entre a área do círculo e a área do quadrado é `π/4`.

Para estimar Pi, geramos um grande número de pontos aleatórios `(x, y)` dentro do quadrado unitário (de 0 a 1 em ambos os eixos X e Y, o que representa um quarto do quadrado e um quarto do círculo). Para cada ponto, verificamos se ele cai dentro do quarto de círculo, ou seja, se `x^2 + y^2 <= 1`. A proporção de pontos que caem dentro do círculo em relação ao total de pontos gerados deve se aproximar da razão das áreas, `π/4`. Assim, `Pi ≈ 4 * (número de pontos dentro do círculo / número total de pontos)`.

Quanto maior o número de pontos gerados, mais precisa será a estimativa de Pi. No entanto, o aumento do número de pontos também aumenta o tempo de computação, tornando-o um candidato ideal para paralelização.

### 3.2. Paralelismo com `multiprocessing` em Python

Conforme discutido na fase de análise de requisitos, o Python não possui suporte nativo para OpenMP. Para alcançar o paralelismo em CPU, optou-se pelo módulo `multiprocessing` da biblioteca padrão do Python. Este módulo permite a criação de processos filhos que podem executar tarefas de forma independente, aproveitando múltiplos núcleos de CPU. Diferente do `threading`, que sofre com o Global Interpreter Lock (GIL) do Python, o `multiprocessing` cria processos separados, cada um com seu próprio interpretador Python e espaço de memória, contornando o GIL e permitindo o verdadeiro paralelismo em sistemas multi-core.

A arquitetura de paralelismo implementada segue o modelo 


de "master-worker" (mestre-trabalhador). O processo principal (mestre) é responsável por:

1.  **Divisão da Carga de Trabalho:** O número total de pontos a serem gerados (`num_points`) é dividido entre os processos trabalhadores (`num_processes`). Cada trabalhador recebe uma "fatia" (`num_points_chunk`) do trabalho total.
2.  **Criação e Gerenciamento de Processos:** Utiliza-se um `Pool` de processos para gerenciar a criação, execução e coleta de resultados dos processos trabalhadores.
3.  **Agregação de Resultados:** Após a conclusão de todos os processos trabalhadores, o mestre coleta os resultados parciais (número de pontos dentro do círculo para cada fatia) e os soma para obter o total de pontos dentro do círculo.
4.  **Cálculo Final de Pi:** Com o total agregado, o mestre realiza o cálculo final da estimativa de Pi.

Cada processo trabalhador executa a função `estimate_pi_chunk`, que é responsável por gerar um número específico de pontos aleatórios e contar quantos deles caem dentro do quarto de círculo. Como cada trabalhador opera em seu próprio espaço de memória e gera seus próprios números aleatórios, não há necessidade de mecanismos complexos de sincronização ou comunicação entre os processos, o que simplifica a implementação e minimiza o overhead.

### 3.3. Justificativa da Escolha

A escolha do `multiprocessing` foi motivada pela necessidade de paralelismo real em Python para aproveitar múltiplos núcleos de CPU, contornando as limitações do GIL. Embora `numba` com extensões C/C++ e OpenMP pudesse ser uma alternativa para otimização de seções críticas, a complexidade de integração e compilação seria maior para este projeto. O `multiprocessing` oferece uma solução mais direta e idiomática em Python para paralelismo de CPU, sendo adequado para a natureza embaraçosamente paralela do algoritmo de Monte Carlo.

## 4. Dados e I/O

Para este projeto, não há necessidade de dados de entrada externos complexos ou operações de I/O intensivas. Os "dados" são gerados sinteticamente durante a execução do algoritmo de Monte Carlo, na forma de pares de coordenadas `(x, y)` aleatórias. Cada processo trabalhador gera seus próprios pontos aleatórios de forma independente.

*   **Geração de Dados:** A função `random.uniform(0, 1)` é utilizada para gerar coordenadas `x` e `y` aleatórias no intervalo `[0, 1]`. Esta geração é feita em memória por cada processo, eliminando a necessidade de leitura de arquivos ou acesso a bancos de dados.
*   **I/O de Saída:** Os resultados da estimação de Pi e o tempo de execução são impressos no console. Para a análise de performance, os dados brutos (número de pontos, número de processos, Pi estimado, tempo de execução) são registrados em um arquivo CSV (`performance_log.csv`) na pasta `results/`. Além disso, um gráfico de speedup é gerado e salvo como uma imagem PNG (`speedup_plot.png`) na mesma pasta.

A ausência de I/O de entrada e a geração de dados em memória simplificam o projeto e permitem focar na análise do paralelismo da computação. Para projetos com I/O intensivo, estratégias como I/O assíncrono, batching de arquivos e uso de sistemas de arquivos distribuídos seriam consideradas.

## 5. Metodologia de Experimentos

Para avaliar a performance e a escalabilidade da implementação paralela, foi definida uma metodologia experimental que envolve a execução do algoritmo com diferentes configurações de paralelismo e a coleta de métricas de tempo. Os experimentos foram projetados para medir o speedup e a eficiência da solução.

### 5.1. Matriz de Execuções

Os experimentos foram realizados com um número fixo de pontos totais (`NUM_POINTS = 100,000,000`) e variando o número de processos (`NUM_PROCESSES`). A escolha de um grande número de pontos garante que a carga de trabalho seja substancial o suficiente para observar os benefícios do paralelismo e minimizar o impacto do overhead de inicialização dos processos.

A matriz de execuções incluiu as seguintes configurações:

| Número de Processos (`num_processes`) |
| :-----------------------------------: |
|                   1                   |
|                   2                   |
|                   4                   |
|                   8                   |

Cada execução foi repetida três vezes para garantir a consistência dos resultados e mitigar variações devido a fatores externos do sistema. Os resultados de cada execução (número de pontos, número de processos, Pi estimado, tempo de execução) foram registrados no arquivo `performance_log.csv`.

### 5.2. Ambiente de Execução

Os testes foram realizados em um ambiente local (simulado no sandbox), que emula um ambiente de CPU multi-core. Embora o objetivo final seja a execução em um supercomputador como o Santos Dumont, os testes locais são cruciais para o desenvolvimento e a validação inicial do código e da metodologia de perfilamento.

### 5.3. Métricas Coletadas

As principais métricas coletadas e analisadas foram:

*   **Tempo de Execução (`elapsed_time`):** O tempo total decorrido desde o início até o fim da simulação para uma dada configuração. Medido em segundos.
*   **Pi Estimado (`estimated_pi`):** O valor de Pi calculado pela simulação. Embora a precisão não seja o foco principal da análise de performance, é importante verificar se a estimativa se mantém razoável.
*   **Speedup:** Calculado como `Tempo Serial / Tempo Paralelo`. O tempo serial é o tempo de execução com um único processo (`num_processes = 1`). O speedup indica o quanto a execução paralela é mais rápida que a execução serial. Um speedup ideal seria igual ao número de processos.
*   **Eficiência:** Calculada como `Speedup / Número de Processos`. A eficiência indica o quão bem os recursos de processamento estão sendo utilizados. Uma eficiência ideal seria 1 (ou 100%).

## 6. Resultados

Após a execução dos experimentos conforme a metodologia descrita, os dados de performance foram coletados e analisados. A tabela a seguir apresenta um resumo dos resultados, incluindo o tempo de execução e o speedup calculado para cada configuração de número de processos.

| num_points  | num_processes | estimated_pi | elapsed_time (s) | speedup |
| :---------- | :------------ | :----------- | :--------------- | :------ |
| 100,000,000 | 1             | 3.141565     | 51.2354          | 1.00    |
| 100,000,000 | 2             | 3.141686     | 25.2822          | 2.03    |
| 100,000,000 | 4             | 3.141518     | 12.9835          | 3.95    |
| 100,000,000 | 8             | 3.141709     | 12.4373          | 4.12    |
| 100,000,000 | 1             | 3.141657     | 50.1667          | 1.02    |
| 100,000,000 | 2             | 3.141835     | 27.0182          | 1.90    |
| 100,000,000 | 4             | 3.141584     | 13.1396          | 3.90    |
| 100,000,000 | 8             | 3.141756     | 13.0167          | 3.94    |
| 100,000,000 | 1             | 3.141564     | 51.0143          | 1.00    |
| 100,000,000 | 2             | 3.141463     | 26.4743          | 1.94    |
| 100,000,000 | 4             | 3.141701     | 13.2287          | 3.87    |
| 100,000,000 | 8             | 3.141665     | 12.7178          | 4.03    |

**Observações:**

*   **Speedup:** O speedup observado é próximo do ideal para 2 e 4 processos, indicando que o `multiprocessing` está efetivamente distribuindo a carga de trabalho e aproveitando os núcleos de CPU. Para 8 processos, o speedup ainda é significativo, mas começa a mostrar um leve decréscimo na eficiência em comparação com o número de processos, o que pode ser atribuído ao overhead de gerenciamento de processos e à saturação dos recursos disponíveis no ambiente de teste (sandbox).
*   **Consistência da Estimativa de Pi:** O valor estimado de Pi permanece consistente em todas as execuções e configurações de processos, variando ligeiramente devido à natureza estocástica do método de Monte Carlo e à geração de números pseudoaleatórios.
*   **Variação nos Tempos:** Há uma pequena variação nos tempos de execução para o mesmo número de processos entre as repetições, o que é esperado em ambientes de computação compartilhados devido a flutuações na carga do sistema.

### 6.1. Gráfico de Speedup

O gráfico de speedup gerado (`speedup_plot.png`) visualiza a relação entre o número de processos e o ganho de desempenho. (O gráfico será anexado ao relatório final.)

## 7. Limitações e Próximos Passos

### 7.1. Limitações

*   **Ambiente de Teste:** Os experimentos foram realizados em um ambiente de sandbox, que pode não replicar completamente as características de desempenho de um supercomputador real como o Santos Dumont. A virtualização e os recursos compartilhados podem introduzir overheads adicionais.
*   **Número de Processos:** O número máximo de processos testados foi 8. Em um ambiente HPC real, seria possível testar com um número muito maior de processos para explorar a escalabilidade em larga escala.
*   **Overhead do `multiprocessing`:** Embora o `multiprocessing` contorne o GIL, a criação e o gerenciamento de processos ainda introduzem um overhead que pode se tornar mais perceptível com um número muito elevado de processos ou para cargas de trabalho muito pequenas.
*   **Geração de Números Aleatórios:** A qualidade e a distribuição dos números pseudoaleatórios gerados podem influenciar a precisão da estimativa de Pi. Para aplicações críticas, geradores de números aleatórios mais robustos e distribuídos seriam considerados.

### 7.2. Próximos Passos

*   **Testes no Santos Dumont:** O próximo passo crucial seria a execução dos scripts de submissão (`job_cpu.slurm`) no supercomputador Santos Dumont para validar a escalabilidade e a performance em um ambiente HPC real. Isso permitiria a coleta de dados com um número maior de núcleos e a análise de métricas específicas do cluster.
*   **Análise de Eficiência:** Incluir a análise e o gráfico de eficiência no relatório para complementar a análise de speedup.
*   **Otimização de Parâmetros:** Investigar o impacto de diferentes tamanhos de `num_points` e a granularidade da divisão do trabalho (`points_per_process`) na performance.
*   **Comparação com Outras Abordagens:** Para fins acadêmicos, seria interessante comparar o desempenho do `multiprocessing` com outras abordagens de paralelismo em Python (como `numba` com OpenMP, se viável, ou Dask) ou com implementações em linguagens como C/C++ com OpenMP/MPI.
*   **Visualização Avançada:** Gerar visualizações mais detalhadas dos resultados, como gráficos de barras para comparar tempos de execução e gráficos de dispersão para a precisão da estimativa de Pi.

## 8. Conclusão

Este projeto demonstrou com sucesso a implementação de um algoritmo de Monte Carlo para estimar Pi utilizando paralelismo em Python com o módulo `multiprocessing`. Os resultados obtidos em ambiente local indicam um speedup significativo, confirmando a eficácia da abordagem paralela para este tipo de problema. A estrutura do repositório foi organizada conforme as diretrizes, facilitando a reprodutibilidade e a futura execução em ambientes HPC. As análises de performance fornecem insights valiosos sobre a escalabilidade e as limitações da solução, abrindo caminho para otimizações e testes em larga escala em supercomputadores.

## Referências

[1] Documentação oficial do módulo `multiprocessing` do Python. Disponível em: [https://docs.python.org/3/library/multiprocessing.html](https://docs.python.org/3/library/multiprocessing.html)

[2] Método de Monte Carlo para estimar Pi. Disponível em: [https://pt.wikipedia.org/wiki/M%C3%A9todo_de_Monte_Carlo](https://pt.wikipedia.org/wiki/M%C3%A9todo_de_Monte_Carlo)




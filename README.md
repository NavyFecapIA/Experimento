# Algorithm Performance Analyzer

Projeto educacional em **Python** que mede e compara o tempo de execução de algoritmos clássicos de **ordenação** e **busca** em conjuntos de dados gerados aleatoriamente (via **NumPy**), com gráficos em **Matplotlib** e saída detalhada no **terminal**.

> **English:** A small terminal-only benchmark that demonstrates computational thinking: how theoretical complexity (Big-O) shows up in measured wall-clock time as `n` grows.

---

## What this experiment does

1. **Gera** quatro arrays aleatórios de inteiros com tamanhos **100, 1000, 5000 e 10 000** (reprodutível com seed).
2. **Ordena** cópias dos mesmos dados com **Bubble Sort**, **Merge Sort** e **Quick Sort**, medindo o tempo com `time.perf_counter()`.
3. **Busca** no array **já ordenado** o **último elemento** (garantido que existe) com **Linear Search** e **Binary Search**, para comparar crescimento **O(n)** vs **O(log n)** sem “sorte” de encontrar cedo.
4. **Gera gráficos** em `output/` e imprime um **resumo** (mais rápido, mais lento, razões e comentário de escala).

**Nota importante:** os **valores exatos** de tempo dependem da CPU, da carga do sistema e da versão do Python. O que importa para o aprendizado é a **forma das curvas** e as **ordens de grandeza** relativas entre algoritmos.

---

## Algorithms (explanation)

### Sorting

| Algorithm     | Typical time        | Extra space | Notes |
|---------------|--------------------|-------------|--------|
| **Bubble Sort** | **O(n²)**          | O(1)        | Comparisons/swaps em “bolhas”; simples de entender, impraticável para n grande. |
| **Merge Sort**  | **O(n log n)**     | O(n)        | Divide e conquista; estável; custo previsível. |
| **Quick Sort**  | **O(n log n)** médio; **O(n²)** pior | O(log n) pilha (típ.) | Particionamento em torno de um pivô; muito usado na prática; aqui o pivô é o último elemento (pior caso em listas já ordenadas). |

### Search (on sorted data)

| Algorithm        | Time        | Notes |
|------------------|------------|--------|
| **Linear Search** | **O(n)**   | Percorre do início ao fim; não usa a ordenação. |
| **Binary Search** | **O(log n)** | Corta o intervalo pela metade a cada passo; exige array ordenado. |

---

## Project structure

```
algorithm-performance-analyzer/
├── dataset_generator.py   # Random arrays (NumPy), sizes 100…10000
├── sorting_algorithms.py  # Bubble, merge, quick + registry
├── search_algorithms.py   # Linear and binary + registry
├── benchmark.py           # Timing harness and run_all()
├── visualization.py       # Matplotlib PNG exports
├── main.py                # CLI + terminal summary
└── README.md
```

---

## Setup and run

**Requirements:** Python 3.10+ recommended (uses `|` union types; 3.9 works with small edits if needed).

```bash
cd algorithm-performance-analyzer
python -m venv .venv
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
pip install "numpy>=1.24" "matplotlib>=3.7"
python main.py
```

**Linux / macOS:**

```bash
source .venv/bin/activate
pip install "numpy>=1.24" "matplotlib>=3.7"
python main.py
```

**Options:**

```text
python main.py --seed 42          # base seed for datasets
python main.py --no-plots         # terminal only, no PNG files
python main.py --output-dir out   # custom folder for figures
```

Figures are written to `output/` by default:

- `sorting_performance.png`
- `search_performance.png`
- `all_algorithms_overview.png`

When one algorithm is vastly slower, the y-axis may use a **log scale** automatically so all curves stay visible.

---

## Expected results and insights

*(Illustrative — your machine will differ.)*

- **Sorting:** **Bubble Sort** costuma explodir quando `n` passa de milhares (crescimento próximo de quadrático). **Merge Sort** e **Quick Sort** permanecem na mesma “faixa” de rapidez relativa, típica de **O(n log n)**, embora constantes e cache afetem qual ganha por pouco.
- **Search:** Para **n** pequeno (100–10 000), ambos algoritmos podem levar **microsegundos**, então a diferença às vezes fica “ruidosária”. A tendência assintótica aparece melhor aumentando **n** (ex.: 10⁶) ou repetindo a busca muitas vezes e tirando média (extensão natural do projeto).
- **Escalabilidade:** O algoritmo que **escala melhor** com `n` grande é o com **complexidade menor**: ordenação → merge/quick em vez de bubble; busca em dados ordenados → binary em vez de linear.

O programa imprime ainda um **snapshot** do crescimento do tempo entre o menor e o maior `n` testado, para cada ordenador.

---

## Why `perf_counter`?

O módulo `time` oferece `perf_counter()` — relógio monotônico de alta resolução, adequado para **benchmarks** curtos. `time.time()` pode ser afetado por ajustes de relógio do sistema; para este projeto, `perf_counter()` é a escolha usual.

---

## Possible extensions (for students)

- Repetir cada medição **k** vezes e usar **mediana** ou **média**.
- Adicionar **Timsort** (com `sorted()` nativo) como referência “da vida real”.
- Testar **Quick Sort** em dados já ordenados vs aleatórios para ver o pior caso.
- Aumentar **n** só para merge/quick e **pular** bubble acima de um limiar para não esperar minutos.

---

## Licença

Uso educacional livre — adapte às aulas ou ao portfólio citando a origem do experimento.

# Genetic Algorithm for the Traveling Salesman Problem (TSP)

This project implements a **Genetic Algorithm (GA)** to solve the **Traveling Salesman Problem (TSP)**. The algorithm simulates biological evolution using selection, crossover, and mutation to optimize the route between cities.

---

## Features
- Two selection methods:
  - Roulette-Wheel Selection
  - Tournament Selection
- Configurable parameters:
  - Population size
  - Number of generations
  - Mutation rate
  - Crossover rate
- Tools for analyzing:
  - Best parameters (for both selection methods)
  - Mutation rate performance

---

## How It Works
1. Initialization – A population of random routes (chromosomes) is created.
2. Evaluation – Each chromosome is evaluated using the total distance (fitness = 1/distance).
3. Selection – Chromosomes are selected based on roulette-wheel or tournament selection.
4. Crossover – Two parent chromosomes produce offspring by exchanging parts of their route.
5. Mutation – A small change is introduced by swapping two cities.
6. Succession – The new population replaces the old one.
7. Steps 2–6 are repeated for the specified number of generations.

---

## Running the Program
### Requirements
- Python 3.8+
- matplotlib

Install dependencies:
```bash
pip install matplotlib
```

### Run
```bash
python genetic.py
```

This will:
- Test different parameters using roulette and tournament selection.
- Analyze performance for different mutation rates.

---

## Example Output
```
roulette selection
population size 100
generations 500
mutation_rate 0.1
crossover rate 0.5
best mean 28.347

tournament selection
population size 50
generations 100
mutation_rate 0.05
crossover rate 0.1
best mean 29.873

mutation rate: 0.5 mean 30.842
mutation rate: 0.6 mean 31.102
...
```
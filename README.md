# 🚪 CSIS405-proj: Chest Drawer Sulotion

**Course:** CSIS 405  
**Semester:** Fall 2026  
**Project:** Chest Drawer problem(6)

---

## Team Members

| Name | Student ID |
|:-----|:-----------|
| Khaled Ahmad    | S00032746 |
| Yousef Aman     | S00062071 |
| Nourah Al-Hamdan| S00032629 |


## Project Overview

A chest drawer has n drawers stacked vertically. Each drawer is either locked
or unlocked.

A locked drawer is considered "secured" only if the drawer directly above it is
also locked. If the drawer above is unlocked, someone can reach the items inside
the locked drawer through the unlocked drawer above it.

The top drawer (drawer #1) is special: since there is no drawer above it, it is
always considered secured when it is locked.

Given:
  n = total number of drawers
  s = exact number of drawers that must be secured

Task: Count how many different lock/unlock configurations of the n drawers
result in exactly s secured drawers.

Example:
  n = 6, s = 3
  There are 9 valid configurations.

### ALGORITHMS

1. Brute Force
   - Enumerates every 2^n possible lock/unlock combination.
   - Checks each combination to count secured drawers.
   - Simple but exponential time O(2^n * n). Only practical for small n.

2. Dynamic Programming (DP)
   - Builds a table dp[i][j][k] where:
       i = number of drawers processed so far
       j = number of secured drawers so far
       k = state of the i-th drawer (0 = unlocked, 1 = locked)
   - Runs in O(n * s) time and O(n * s) memory.
   - Recommended for larger inputs.

---

## Getting Started

### Prerequisites

- [Git](https://git-scm.com/downloads)
- [Python 3.x](https://www.python.org/downloads/)
> **Note:** No external dependencies required all imports use the Python standard library.

### Installation

**Linux / macOS**

```bash
git clone https://github.com/Khaq8/CSIS405-project.git
cd CSIS405-project
python3 main.py
```

**Windows**

```powershell
git clone https://github.com/Khaq8/CSIS405-project.git
cd CSIS405-project
py main.py
```

> **Note:** On Windows, use `py` instead of `python` if the command isn't recognized. On some Linux distributions, use `python3` if `python` isn't found. Verify your installation with `python3 --version` or `py --version`.

---
## ✨ Features Implemented
When you run the program, you choose one of two options:

Option 1 - Single Combination
  - Prompts you to enter n and s manually.
  - Runs both Brute Force and Dynamic Programming.
  - Prints the count and execution time for each method.

Option 2 - Batch File Processing
  - Reads multiple (n, s) pairs from inputs.txt.
  - Uses Dynamic Programming only.
  - Writes all results to output.txt.

INPUT FORMAT (inputs.txt)
--------------------------------------------------------------------------------
One pair per line, separated by whitespace:
  n s

Example inputs.txt:

  6 3
  
  10 4
  
  5 2
  
  8 1

Blank lines are ignored.

OUTPUT FORMAT (output.txt)
--------------------------------------------------------------------------------
n=6, s=3 | DP: 9 | Time: 0.003 ms

n=6, s=4 | DP: 6 | Time: 0.004 ms

n=6, s=5 | DP: 1 | Time: 0.004 ms

n=6, s=6 | DP: 1 | Time: 0.005 ms

---

## 📂 Project Structure

```
CSIS405-proj/
├── main.py
├── inputs.txt
├── output.txt
└── README.md
```   

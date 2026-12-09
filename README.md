================================================================================
 CHEST DRAWER SECURED COMBINATIONS - README
================================================================================

PROBLEM DESCRIPTION
--------------------------------------------------------------------------------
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

ALGORITHMS
--------------------------------------------------------------------------------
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

PROGRAM FEATURES
--------------------------------------------------------------------------------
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
One line per processed input:
  n=6, s=3 | DP: 9 | Time: 0.012 ms

HOW TO RUN
--------------------------------------------------------------------------------
1. Save the Python code as main.py (or any .py file).
2. Create inputs.txt in the same folder if you plan to use Option 2.
3. Run the script:
       python main.py
4. Select 1 or 2 from the menu.

NOTES
--------------------------------------------------------------------------------
- Brute force becomes slow for n > 22 approximately.
- DP handles edge cases such as n = 0 or s > n correctly.
- Make sure inputs.txt exists before choosing Option 2, otherwise the program
  will report that the file was not found.

# CSIS405-project

# Empirical Analysis of Insertion Sort

Experimental evaluation of **Insertion Sort** counting exact comparisons and element shifts across Sorted, Random, and Reversed inputs ($n = 100$ to $5,000$), plotted against theoretical $O(n)$ and $O(n^2)$ curves and compared with **Merge Sort**.

## Project Structure
- `insertion_analysis.py`: Insertion Sort instrumented with comparison/shift counters, benchmark runner, and curve plotter (`insertion_curves.png`).
- `test_insertion.py`: Unit tests validating exact comparison and shift counts against lecture examples.
- `REPORT.md`: One-page summary report comparing Insertion Sort vs. Merge Sort, plus the Essay Question analysis.

## How to Run
    pip install matplotlib
    python test_insertion.py
    python insertion_analysis.py

## Performance Curves
![Insertion Sort Curves](insertion_curves.png)
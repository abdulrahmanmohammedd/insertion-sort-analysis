# Project Report: Empirical Analysis of Insertion Sort

## 1. Experimental Results ($n = 100$ to $5,000$)
We instrumented Insertion Sort to count exact element comparisons and shifts across **Sorted**, **Random**, and **Reversed** arrays, comparing execution time against **Merge Sort**:

| Input Type | Size ($n$) | Insertion Time | Merge Time | Comparisons | Shifts |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Sorted** | 100 | 0.00001s | 0.00007s | 99 | 0 |
| **Sorted** | 1,000 | 0.00008s | 0.00067s | 999 | 0 |
| **Sorted** | 5,000 | 0.00042s | 0.00394s | 4,999 | 0 |
| **Random** | 100 | 0.00017s | 0.00008s | 2,398 | 2,301 |
| **Random** | 1,000 | 0.01774s | 0.00104s | 250,962 | 249,967 |
| **Random** | 5,000 | 0.44964s | 0.00599s | 6,249,761 | 6,244,768 |
| **Reversed** | 100 | 0.00035s | 0.00007s | 4,950 | 4,950 |
| **Reversed** | 1,000 | 0.03493s | 0.00073s | 499,500 | 499,500 |
| **Reversed** | 5,000 | 0.87454s | 0.00401s | 12,497,500 | 12,497,500 |

*(See `insertion_curves.png` for the runtime comparison and normalized $O(n)$ vs. $O(n^2)$ growth curves.)*

## 2. Insertion Sort vs. Merge Sort Comparison
* **Sorted Inputs:** Insertion Sort beats Merge Sort by nearly **10×** at $n=5,000$ (`0.00042s` vs `0.00394s`) because it performs exactly $n - 1 = 4,999$ comparisons and $0$ shifts.
* **Random & Reversed Inputs:** At $n=5,000$, Insertion Sort degrades quadratically (`0.44964s` random, `0.87454s` reversed), whereas Merge Sort remains $O(n \log n)$ at `~0.004s–0.006s` (over **100× faster** on reversed data).

## 3. Essay Analysis: Why Insertion Sort is Efficient for Small/Nearly Sorted Inputs
1. **Asymptotic Running Times:** Best case is $\Omega(n)$ (already sorted); average and worst cases are $\Theta(n^2)$ (random and reverse-sorted, requiring $\frac{n(n-1)}{2}$ operations).
2. **Shifts Drive the Cost:** Each inversion forces elements to shift right in memory (`a[j+1] = a[j]`). On $n=5,000$ reversed elements, $12,497,500$ array writes dominate CPU time. When nearly sorted, inversions are few, so shifts stay $O(n)$.
3. **Time–Space Trade-off:** Insertion Sort is **in-place** using $O(1)$ extra memory with tiny constant overhead, whereas Merge Sort requires $O(n)$ auxiliary arrays and recursive call overhead. Thus, Insertion Sort is ideal for small arrays ($n \le 32$) and nearly sorted streams (used as the base case inside Timsort).
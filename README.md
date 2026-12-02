# alche-interview

Collection of interview-style algorithm projects.

## minimum_operations

`minOperations(n)` returns the fewest number of `Copy All` and `Paste`
operations needed to get exactly `n` `H` characters in a file that starts
with one `H`, or `0` if `n` is impossible. The answer is the sum of the
prime factors of `n`.

- `0-minoperations.py`: implementation
- `0-main.py`: test script

## rain

`rain(walls)` returns how many square units of water are retained after
it rains over a list of non-negative integers representing wall heights
(width 1). The ends of the list do not retain water, and an empty list
returns `0`. Solved in a single pass with two pointers, O(n) time and
O(1) space, without importing any module.

- `0-rain.py`: implementation
- `0_main.py`: test script

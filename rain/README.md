# rain

`rain(walls)` returns how many square units of water are retained after
it rains over a list of non-negative integers representing wall heights
(width 1). The ends of the list do not retain water, and an empty list
returns `0`.

Solved in a single pass with two pointers, O(n) time and O(1) space,
without importing any module.

## Files

- `0-rain.py`: implementation of `rain(walls)`
- `0_main.py`: test script

## Usage

    $ ./0_main.py
    6
    6

## Requirements

- Ubuntu 14.04 LTS, `python3` (3.4.3)
- PEP 8 style

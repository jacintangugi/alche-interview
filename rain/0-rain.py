#!/usr/bin/python3
"""
Module for calculating how much rainwater is retained by a set of walls.
"""


def rain(walls):
    """
    Calculate how many square units of water are retained after it rains.

    Args:
        walls (list): non-negative integers representing wall heights,
                      each wall having a width of 1.

    Returns:
        int: total amount of rainwater retained. 0 if walls is empty.
    """
    if not walls:
        return 0

    left = 0
    right = len(walls) - 1
    left_max = 0
    right_max = 0
    total = 0

    while left < right:
        if walls[left] < walls[right]:
            if walls[left] >= left_max:
                left_max = walls[left]
            else:
                total += left_max - walls[left]
            left += 1
        else:
            if walls[right] >= right_max:
                right_max = walls[right]
            else:
                total += right_max - walls[right]
            right -= 1

    return total

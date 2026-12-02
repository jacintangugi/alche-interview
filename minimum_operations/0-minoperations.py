#!/usr/bin/python3
"""
Module for calculating the minimum operations needed to reach
exactly n 'H' characters using only Copy All and Paste.
"""


def minOperations(n):
    """
    Calculate the fewest number of operations needed to result
    in exactly n 'H' characters in the file.

    Args:
        n (int): The target number of 'H' characters.

    Returns:
        int: The minimum number of operations, or 0 if n is
             impossible to achieve.
    """
    if not isinstance(n, int) or n < 2:
        return 0

    operations = 0
    divisor = 2

    while n > 1:
        while n % divisor == 0:
            operations += divisor
            n //= divisor
        divisor += 1

    return operations

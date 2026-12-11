# Tiny LIS — Shortest Python Subsequence Solver

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/walterhayes1918-lab/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/walterhayes1918-lab/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A 477-byte Python solver for the longest strictly increasing subsequence (LIS) problem — the shortest valid entry wins.

## Algorithm

Patience sorting with `bisect_left`: each value replaces the first pile top that is
greater than or equal to it, so equal values never extend a subsequence — exactly
the strictly-increasing rule. One pass, O(n log n) time, O(L) memory where L is
the LIS length.

## Contract

- If `/input` holds `*.in` files, each is solved into `/output/<id>.out`.
- Otherwise the solver reads test cases from stdin and prints one answer per line.
- Input: integer `T`, then per test case an integer `N` followed by `N` signed
  32-bit integers (whitespace-separated parsing, so line layout does not matter).
- Output: one line per test case with the LIS length.

## Verification

Fuzzed against an independent O(n²) DP reference: 1574 cases, 0 mismatches
(300 random stdin batches, T=50 batch, 41 file-mode `.in` files including the
public sample `3 1 5`, plus a random N=50000 case solved in 0.07 s).

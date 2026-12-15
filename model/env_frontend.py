"""Envelope front end: shift-only HPF -> |y| (saturating) -> boxcar accumulate-and-dump by D -> round.
Input: Q1.15 samples. Output: 16b unsigned envelope samples at f_in/D.

Status: TODO (P1). See docs/spec.md §6.3(1), §7.
"""

"""inc_k = (ORDER_k[Q8.8] * SHAFT_INC[24b]) >> 8, wrapped to 24b; alias flag if inc_k >= 2^23.
Must model the exact latch / shadow -> active timing chosen in docs/spec.md.

Status: TODO (P1). See docs/spec.md §6.3(3), §6.4.
"""

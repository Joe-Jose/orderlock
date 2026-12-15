"""K order-locked DFT bins: per env sample, phase_k += inc_k; I_k += round18(env*cos); Q_k += round18(env*sin).
28b accumulators, cleared at window start; only bins in active_mask are updated.

Status: TODO (P1). See docs/spec.md §6.3(4).
"""

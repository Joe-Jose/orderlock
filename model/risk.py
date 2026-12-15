"""score = sum(W_k * f_k) + B (int8 weights); LOW/MID/HIGH vs T_LO/T_HI;
GREEN/AMBER/RED FSM with M_UP/M_DN debounce; irq on entry to AMBER/RED; active_mask select.

Status: TODO (P1). See docs/spec.md §6.3(6).
"""

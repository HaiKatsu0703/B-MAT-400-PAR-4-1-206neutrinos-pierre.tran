##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-206neutrinos-pierre.tran
## File description:
## calc
##

import math as m

def arith_mean(n, a, new_value):
    res = 0
    i = 0
    res = ((a * n) + new_value) / (n + 1)
    return (res)

def quadratique_avr(set):
    len_set = len(set)
    res = 0;

    for i in range (0, len_set):
        res += pow(set[i], 2);
    final = 1/len_set
    final = m.sqrt(final)
    return final

def quadratique_avr_single(pred, newValue, n):
    return pred + ((newValue - average) / (n+1))

def harmonic_avr(set):
    len_set = len(set)
    res = 0;

    for i in range (0, len_set):
        res += pow(set[i], 2);
    final = 1/len_set
    return final

def harmonic_avr_single(arith_mean, newValue, n, harmonic_mean):
    yo = arith_mean / (((1 / harmonic_mean) * ((arith_mean - 1) + (1 / newValue))))
    res = n+1 / (m.pow(arith_mean * n, -1) + (m.pow(newValue, -1)))
    return yo

def get_rms_avr(sd, arim_avr):
    return m.sqrt(m.pow(sd, 2) + m.pow(arim_avr, 2))

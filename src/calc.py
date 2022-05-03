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
    res = ((a * (n-1)) + new_value) / (n)
    return (res)

#def quadratique_avr(set):
#    len_set = len(set)
#    res = 0;
#
#    for i in range (0, len_set):
#        res += pow(set[i], 2);
#    final = 1/len_set
#    final = m.sqrt(final)
#    return final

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
    res = n / (((1 / harmonic_mean) * (n - 1)) + (1 / newValue))
    return res

def get_rms_avr(root, n, newValue):
    return m.sqrt((root**2 * (n-1) + newValue**2)/n)

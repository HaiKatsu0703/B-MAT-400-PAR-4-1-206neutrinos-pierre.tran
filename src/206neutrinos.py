#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-206neutrinos-pierre.tran [WSL: Ubuntu-18.04]
## File description:
## 206neutrinos
##

from os import truncate
from src.calc import get_rms_avr
import math as m
import sys

def error(argv):
    if (len(argv) != 5):
        print("Wrong number of arguments")
        return False

    for i in range (1, len(argv)):
        if argv[i].isdigit() == 0:
            print("Wrong arguments")
            return False
    return True

def arith_mean(n, a, new_value):
    res = 0
    i = 0
    res = ((a * n) + new_value) / (n + 1)
    return (res)

def main(argv):
    if error(argv) == False:
        exit(84)
    x = arith_mean(int(argv[1]), int(argv[2]), 299042);
    print("rms:" + str(get_rms_avr(int(argv[4]), x)))
    res = get_rms_avr(int(argv[4]), x)
    res = m.trunc(res * 100)
    print(str(res / 100))


if (__name__ == "__main__"):
    main(sys.argv)
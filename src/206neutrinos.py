#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-206neutrinos-pierre.tran [WSL: Ubuntu-18.04]
## File description:
## 206neutrinos
##

from os import truncate
from src.calc import get_rms_avr
from src.calc import harmonic_avr_single
from src.calc import arith_mean
import math as m
import sys


class neutrinos:
    nv = 0
    a_mean = 0
    r_mean = 0
    h_mean = 0
    sd = 0

def init_class(argv, z):
    z.nv = int(argv[1])
    z.a_mean = int(argv[2])
    z.h_mean = int(argv[3])
    z.sd = int(argv[4])

def error(argv):
    if (len(argv) != 5):
        print("Wrong number of arguments")
        return False

    for i in range (1, len(argv)):
        if argv[i].isdigit() == 0:
            print("Wrong arguments")
            return False
    return True

def check_input(str):
    if (str == "END"):
        return False
    if str.isdigit() == 0:
        print("Argument not a number")
        return False
    return True

def loop(z):
    while (1):
        str_input = input("Enter next value: ")
        if (check_input(str_input) == False):
            break
        z.nv += 1
        z.a_mean = arith_mean(z.nv, z.a_mean, int(str_input))
        print("\tNumber of values:    " + str(z.nv))
        z.r_mean = get_rms_avr(z.sd, z.a_mean)
        
        z.r_mean = m.trunc(z.r_mean * 100)
        z.r_mean /= 100

        deviation = m.sqrt(m.pow(z.r_mean, 2) - pow(z.a_mean, 2))
        #h = z.nv / ((1 / z.h_mean) + ((z.nv - 1) / z.h_mean))

        z.h_mean = harmonic_avr_single(z.a_mean, int(str_input), z.nv, z.h_mean)
        z.h_mean = m.trunc(z.h_mean * 100)
        z.h_mean /= 100

        print("\tStandard deviation:  " + str(round(deviation, 2)))
        print("\tArithmetic mean:     " + str(round(z.a_mean, 2)))
        print("\tRoot mean square:    " + str(z.r_mean))
        print("\tHarmonic mean:       " + str(z.h_mean) + "\n")


def main(argv):
    if error(argv) == False:
        exit(84)
    
    z = neutrinos()
    init_class(argv, z)

    loop(z)
    #print("H: " + str(harmonic_avr_single(int(argv[2]), 299042, int(argv[1]), int(argv[3]))))


if (__name__ == "__main__"):
    main(sys.argv)
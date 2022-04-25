#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-206neutrinos-pierre.tran [WSL: Ubuntu-18.04]
## File description:
## 206neutrinos
##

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

def main(argv):
    if error(argv) == False:
        exit(84)


if (__name__ == "__main__"):
    main(sys.argv)
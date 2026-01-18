#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jan 11 12:03:09 2026

@author: fkung
"""
hexNumbers = {
    '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
    'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15
}
def hexToDec(hexNum):
    dec_num = 1
    hex_place = 1
    dec_total = 0
    pass
    for c in hexNum: # check each char in a string, doesn't need index to access.
        # i = 0, 1, 2...
        if c not in hexNumbers:
            return None

    # for i in range((len(hexNum)) -1, -1, -1):
    #     # #  reverse, i = 2, 1, 0
    #     # print(i)
    #     # print(hexNumbers[hexNum[i]])
    #     dec_num = hex_place * hexNumbers[hexNum[i]]
    #     dec_total += dec_num
    #     # print(dec_num)
    #     hex_place *= 16
    # return dec_total

    # the anwser - using exponent, much better
    converted = 0
    exponent = len(hexNum) -1
    print(exponent)
    for char in hexNum:
        converted += hexNumbers[char] * (16 ** exponent)
        exponent -= 1
    return converted

print(hexToDec('A2'))
# print(hexToDec('spam spam spam'))

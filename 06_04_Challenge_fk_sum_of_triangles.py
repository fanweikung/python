#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jan 14 09:43:06 2026

@author: fkung
"""

# I got this right by looking at the hint (yay!).
# I don't understand the math part :(
def triangle(num):
    if num == 1:
        return num
    return num + triangle(num - 1)

def square(num):
    pass
    return triangle(num - 1) + triangle(num)

print(square(5))
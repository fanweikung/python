#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 13 06:35:18 2026

@author: fkung
"""

def allPrimesUpTo(num):
    # Your code goes here.
    pass
    
    ## this was the inefficient example
    # primeList = []
    # for number in range(2, num):
    #     for factor in range(2, int(number ** 0.5) + 1):
    #         if number % factor == 0:
    #             break
    #     else:
    #         # print(f'{number} is prime!')
    #         primeList.append(number)
        
    # return (primeList)   
    
    # Imporve efficiency; copy from the answer. I had very vague idea about this.
    primesList = [2]
    for number in range(3, num):
        sqrtNum = number**0.5
        for factor in primesList:
            if number % factor == 0:
                # not prime
                break
            if factor > sqrtNum:
                # It's prime!
                primesList.append(number)
                break
    return primesList

num = 100
print(allPrimesUpTo(num))

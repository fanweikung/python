#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jan 18 09:14:59 2026

@author: fkung
"""

# Python code​​​​​​‌‌‌​‌‌‌‌​‌‌​‌‌‌‌‌‌​​​‌​​‌ below

class NonIntArgumentException(Exception):
    pass

def handleNonIntArguments(func):
    def wrapper(*args):
        pass
        ## this was my original code, which wouldn't capture float
        # try: 
        #    return func(*args)
        # except:
        #     raise NonIntArgumentException('Non Integer Argument')
        # 
        ## This is the answer
        for item in args:
            if type(item) is not int:
                raise NonIntArgumentException('Non Integer Argument')
        return func(*args)
    return wrapper


@handleNonIntArguments
def sum(a, b, c):
    return a + b + c

print(sum(1, 2, 3.0))
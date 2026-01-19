#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan 12 06:36:32 2026

@author: fkung
"""

def encodeString(stringVal):
    # Your code goes here.
    pass
    mylist = []
    
    counter = 0 
    # This was what I missed and scratched my head:
    prevChar = stringVal[0]

    for char in stringVal:
        if (prevChar != char):
            mylist.append((prevChar, counter))
            counter = 0
        prevChar = char
        counter += 1
    
    # I also couldn't have thought of capturing the last when exiting the for loop
    mylist.append((prevChar, counter))
    return(mylist)
        
def decodeString(encodedList):
    # Your code goes here.
    pass
    outputStr = ''

    for x,y in encodedList:
        # [('A', 2), (' ', 1), ('B', 3), ('C', 2), (' ', 1), ('D', 1)]
        outputStr += x*y

    return outputStr

    

            
mystr = 'AA BBBCC D'
encoded = encodeString(mystr)
print(encoded)

decoded = decodeString(encoded)
print(decoded)
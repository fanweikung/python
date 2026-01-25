#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jan 16 06:34:13 2026

@author: fkung
"""

# Python code​​​​​​‌‌‌​‌‌‌‌​​‌‌‌‌​​‌‌​‌​​‌​​ below
class Shape:
    width = 5
    height = 5
    printChar = '#'

    def printRow(self, i):
        raise NotImplementedError("Will be implemented by children extending this class")

    def print(self):
        for i in range(self.height):
            self.printRow(i)    


class Square(Shape):
	def printRow(self, i):
		print(self.printChar * self.width)

class Triangle(Shape):
    pass
    
    # need to add 1 for i == 0 to print # instead of <blank>
    def printRow(self, i):
            print(self.printChar * (i+1)) 

# Print triangel based on width and height passed in.
class TriangleFlex(Triangle):
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height
        
# Print equaliteral (symmetrical triangle
class EqualiteralTriangle(Shape):
    height = 5
    width = height * 2
    
    def printRow(self, i):
        trianglewidth = i * 2 + 1
        # 1, 3, 5...
        padding = int((self.width - trianglewidth)/2) 
        # cast from float 4.5, 3.5, 2.5, 1.5 to int
        print(' ' * padding + self.printChar * trianglewidth)

# s = Square()
# s.print()

# t = Triangle()
# t.print()

# tf = TriangleFlex(5, 10)
# tf.print()

# et = EqualiteralTriangle()
# et.print()
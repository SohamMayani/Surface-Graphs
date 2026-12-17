# Importing Libraries
import math
from sympy import *

# Importing from files

class Equation:

    def __init__(self, writtenEq):
        if (not isinstance(writtenEq, str)):
            raise TypeError("Please write equation in string form!")
        self._eqStr = sympify(writtenEq)

    def heightAt(self, xCoord, yCoord):
        variables = {"x": xCoord, "y": yCoord}
        return self._eqStr.subs(variables).evalf()
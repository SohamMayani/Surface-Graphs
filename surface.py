# Importing Libraries
import math
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
from equation import *

class Surface:

    def __init__(self, equation, xWidth, yWidth, detail=25):
        if (isinstance(equation, str)):
            self._equation = Equation(equation)
        elif (isinstance(equation, Equation)):
            self._equation = equation
        self._xWidth = xWidth
        self._yWidth = yWidth
        self._detail = detail

    def drawSurface(self, presetLow="white", presetHigh="white", inputDetail=1, transparancy=0.4):

        if (inputDetail != 1):
            detail = inputDetail
        else:
            detail = self._detail

        colorAlpha = transparancy

        for x in range(-self._xWidth, self._xWidth, detail):
            glBegin(GL_TRIANGLE_STRIP)
            for y in range(-self._yWidth, self._yWidth + detail, detail):
                coordinate = [x, y]
                glColor4f(*self.rgbAt(*coordinate, presetLow, presetHigh), colorAlpha)
                glVertex3f(*coordinate, self._equation.heightAt(*coordinate))

                coordinate[0] = x + detail
                glColor4f(*self.rgbAt(*coordinate, presetLow, presetHigh), colorAlpha)
                glVertex3f(*coordinate, self._equation.heightAt(*coordinate))
            glEnd()

    def rgbAt(self, x, y, presetLow, presetHigh):
        
        colors = {
            "white": [1.0, 1.0, 1.0],
            "black": [0.0, 0.0, 0.0],
            "red": [1.0, 0.0, 0.0],
            "orange": [0.7, 0.3, 0.0],
            "yellow": [0.7, 0.7, 0.2],
            "green": [0.0, 1.0, 0.0],
            "cyan": [0.0, 0.7, 0.7],
            "blue": [0.0, 0.0, 1.0],
            "violet": [0.7, 0.0, 0.7],
            "pink": [0.7, 0.5, 0.7],
        }

        rDiff = colors[presetHigh][0] - colors[presetLow][0]
        gDiff = colors[presetHigh][1] - colors[presetLow][1]
        bDiff = colors[presetHigh][2] - colors[presetLow][2]
        colorR = sorted([0.0, colors[presetLow][0] + rDiff*(1 - 0.99 ** (self._equation.heightAt(x, y))), 1.0])[1]
        colorG = sorted([0.0, colors[presetLow][1] + gDiff*(1 - 0.99 ** (self._equation.heightAt(x, y))), 1.0])[1]
        colorB = sorted([0.0, colors[presetLow][2] + bDiff*(1 - 0.99 ** (self._equation.heightAt(x, y))), 1.0])[1]
        return [colorR, colorG, colorB]
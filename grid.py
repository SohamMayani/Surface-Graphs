# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
class Grid:
    def __init__(self, size=120, stepSize=10, gtype="cube"):
        self.validInputs(size, stepSize, gtype)
        self._size = size
        self._steps = stepSize
        self._type = gtype

    def drawGrid(self, axis=False):
        if (axis):
            glBegin(GL_LINES)
            # Z axis
            glColor4f(0, 0, 0.6, 1)
            glVertex3f(0, 0, 0)
            glVertex3f(0, 0, self._size)
            # Y axis
            glColor4f(0, 0.6, 0, 1)
            glVertex3f(0, 0, 0)
            glVertex3f(0, self._size, 0)
            # X axis
            glColor4f(0.6, 0, 0, 1)
            glVertex3f(0, 0, 0)
            glVertex3f(self._size, 0, 0)
            glEnd()

        glColor4f(0.4, 0.4, 0.4, 0.3)

        if (self._type == "cube"):
            glBegin(GL_LINES)
            width = self._size/2
            for x1 in range(0, self._size + 1, self._steps):
                for x2 in range(0, self._size + 1, self._steps):
                    glVertex3f(x1-width, width, x2-width)
                    glVertex3f(x1-width, -width, x2-width)
                    glVertex3f(x2-width, x1-width, width)
                    glVertex3f(x2-width, x1-width, -width)
                    glVertex3f(width, x2-width, x1-width)
                    glVertex3f(-width, x2-width, x1-width)
            glEnd()

    @classmethod
    def validInputs(self, i1, i2, i3):
        if (not (isinstance(i1, int) and isinstance(i2, int) and isinstance(i3, str))):
            raise TypeError(f"Could not make grid due to invalid inputs")

    @property
    def size(self):
        return self._size

    @property
    def stepSize(self):
        return self._steps
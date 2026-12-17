# Importing Libraries
import math
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
from grid import *
from equation import *
from surface import *
from tempCam import *
from control import *


def main():

    pygame.init()
    display = (1600, 900)
    # Tell Pygame we are using OpenGL for this window
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    # Creating Camera Viewdistance
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    # gluPerspective(Field of View, Aspect Ratio, Near Clipping Plane, Far Clipping Plane)
    gluPerspective(45, (display[0] / display[1]), 0.1, 10 ** 4)
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Initializing camera position and time
    origin = Origin()
    relPos = [300, 300, 400]
    userCam = Camera(origin, relPos)
    timestamp = 0

    # Creating grid
    grid = Grid(120, 30)

    # Creating test surface
    testEquation = Equation("(x**2 + y**2)/30")
    test2Equation = Equation("(1/5)*x*y + sin(x)")
    testsurface = Surface(testEquation, 50, 50, 20)
    testsurface2 = Surface(test2Equation, 50, 50, 20)

    # Starts clock
    clock = pygame.time.Clock()

    # Simulation loop starts
    while True:
        # Allow user to close program (!IMPORTANT!)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        # Camera movement
        timestamp += 0.02
        relPos[0] = 300 * math.sin(timestamp)
        relPos[1] = 300 * math.cos(timestamp)
        userCam.set_relativePos(relPos)
        userCam.updateCam()

        # Clear the screen's color buffer and depth buffer before drawing the new frame
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)


        # Draw grid
        grid.drawGrid(True)

        # Draw surface
        testsurface.drawSurface("red")
        testsurface2.drawSurface("blue")







        # Apply buffer frame to screen, and take screen into buffer
        pygame.display.flip()

        # FPS Limit
        clock.tick(60)

if __name__ == "__main__":
    main()

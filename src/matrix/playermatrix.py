import numpy as np 
import math
import random
import pygame as pg
from src.matrix.data import (
    constants as c
)

class PlayerMatrix:
    def __init__(self, m: list[list[float | int]] = [[0, 0], [0, 0]], width: int = 0) -> None:
        """m contains first the direction, then the postition"""
        self.direction: np.ndarray = np.array(m[0]) # Guckrichtung
        self.position: np.ndarray = np.array(m[1]) # Position
        self.pov: np.ndarray = np.add(self.direction / (2 * np.linalg.norm(self.direction)), self.position) # Blickpunkt (einfache Vektoraddition von pos + dir; wofür die / 2, bzw was verändert das?)

        self.FOVwidth: int = width # winkel, wie weit man nach links und rechts gucken kann
        self.FOVpoints: np.ndarray = self.getFOVPoints(1)

        self.kleft: bool = False
        self.kright: bool = False



    def setDirection(self, direction: np.ndarray) -> np.ndarray:
        self.direction = direction
        self.pov = np.add(self.direction / (2 * np.linalg.norm(self.direction)), self.position)
        return self.direction

    def rotate(self, angle: int | float, direction: list[bool] = [False, False]) -> np.ndarray:
        self.kleft = direction[0]
        self.kright = direction[1]
        # Boolischer Wert, der überprüft, ob in diese Richtung gedreht wird

        r: np.ndarray = self.rotationsmatrix(math.radians(angle)) # Wird nach dem Winkel (angle) erstellt, zu erklären

        #print(f"Vorherige Richtung: {self.direction}")
        #print(f"Rotationsmatrix für eine Drehung von {angle} Grad: \n{r}")

        self.direction = self.getRotatedMatrix(r) # Multiplikation von den beiden Matrizen
        self.pov = np.add(self.direction / (2 * np.linalg.norm(self.direction)), self.position) # Neue Berechnung des POV, da sich die Richtung ändert

        #print(f"Neue Richtung: {self.direction}\n")
        return self.direction

    def getRotatedMatrix(self, rotating: np.ndarray, toRotate: np.ndarray | None = None) -> np.ndarray:
        if toRotate is None: toRotate = self.direction
        return np.matmul(rotating, toRotate) # Multiplikation von den zwei Matrizen

    def rotationsmatrix(self, angle: float) -> np.ndarray:
        return np.array([
                [round(math.cos(angle), 6), round(-math.sin(angle), 6)],
                [round(math.sin(angle), 6), round(math.cos(angle), 6)]
        ])



    def move(self, m: tuple[float, float] | np.ndarray) -> np.ndarray: # Addition des Bewegungsvektor und der einzelnen Matrizen (Position, POV und FOV Punkte)
        self.position = np.add(self.position, np.array(m))
        self.pov = np.add(self.pov, np.array(m))
        self.FOVpoints = np.add(self.FOVpoints, np.repeat([np.array(m)], len(self.FOVpoints), axis=0)) # erklären!!
        return self.position



    def drawChar(self, screen: pg.Surface, color: pg.Color, fov: bool = False, pov: bool = False) -> None:
        pg.draw.circle(screen, color, self.getPosition(), 5) # type: ignore
        if pov: pg.draw.line(screen, color, self.getPosition(), self.getPosition(self.pov), 3) # type: ignore
        if fov: pg.draw.polygon(screen, color, self.getFOVPointsToDraw(), 2) # type: ignore

    def getFOVPoints(self, scale: int | None = None) -> np.ndarray:
        if scale is None: scale = 100
        return np.array([
            self.position,
            np.add(self.position, scale * self.getRotatedMatrix(self.rotationsmatrix(math.radians(self.FOVwidth)))),
            np.add(self.position, scale * self.getRotatedMatrix(self.rotationsmatrix(math.radians(-self.FOVwidth))))
        ])

    def getFOVPointsToDraw(self) -> list[np.ndarray]:
        return [self.getPosition(item) for item in self.getFOVPoints()]

    def getPosition(self, vector: np.ndarray | None = None) -> np.ndarray:
        if vector is None: vector = self.position
        return np.array([
            vector[0] * 50,
            c.SCREEN_HEIGHT - vector[1] * 50
        ])



    def checkAngle(self, point: np.ndarray) -> float:
        v = np.subtract(point, self.position)

        scaleProduct = np.dot(self.direction, v)
        totalLength = round(np.linalg.norm(self.direction), 6) * round(np.linalg.norm(v), 6)

        acos = round(scaleProduct / totalLength, 5)
        if acos > 1: math.floor(acos) # speichert nix, aber erzeugt (glaube ich) den error
        try:
            return round(math.degrees(math.acos(acos)), 3)
        except ValueError:
            print("You Lost!")
            exit(0)

    def checkIfPointInFOV(self, point: np.ndarray) -> bool:
        return self.checkAngle(point) < self.FOVwidth


if "__main__" == __name__:
    """
    p = PlayerMatrix([[0, 1], [1, 1]], 30)
    print(p.rotate(-30))
    print(p.checkAngle(np.array([3, 3])))
    """
    print(hex(random.randint(0, 255))[2:])

"""
ToDo:
- FOV zeichnen
- Turn based oder multi threated?
- Hindernisse
"""

import numpy as np 
#import math
import pygame as pg
from src.matrix.playermatrix import PlayerMatrix
from src.matrix.data import(
    constants as c,
    colours as co
)

class Obstacles:
    def __init__(self) -> None:
        self.obstacles: list[Obstacle] = []

class Obstacle:
    def __init__(self, verticies: list[list[float | int]], color: pg.Color = pg.Color("#000000")) -> None:
        self.verticy: np.ndarray = np.array(verticies[0])
        self.directionx: np.ndarray = np.array(verticies[1])
        self.directiony: np.ndarray = np.array(verticies[2])
        self.color: pg.Color = color

    def __repr__(self) -> str:
        return f"{self.verticy}"



    def draw(self, screen: pg.Surface, color: pg.Color) -> None:
        pg.draw.polygon(screen, color, self.getVerticiesPostitions()) # type: ignore
        pg.draw.line(screen, co.BLACK, self.verticy + self.directionx, self.verticy + self.directiony, 3) # type: ignore

    def getVerticies(self) -> np.ndarray:
        return np.array([
            [0, 0], 
            self.directionx, 
            self.directiony
        ])

    def getVerticiesPostitions(self) -> np.ndarray:
        return np.array([self.getPosition(self.verticy + item) for item in self.getVerticies()])
    
    def getPosition(self, vector: np.ndarray) -> np.ndarray:
        return np.array([
            vector[0] * 50,
            c.SCREEN_HEIGHT - vector[1] * 50
        ])



    def checkTwoPlayers(self, p: PlayerMatrix, e: PlayerMatrix) -> tuple[bool, np.ndarray]:
        #print(np.array([e.position - p.position, self.directionx]))
        #print(np.array(self.verticy - p.position))
        d: np.ndarray = e.position - p.position

        solx: np.ndarray = np.linalg.solve(
            np.array([
                [d[0], -self.directionx[0]],
                [d[1], -self.directionx[1]]
            ]), 
            np.array(self.verticy - p.position)
        )

        soly: np.ndarray = np.linalg.solve(
            np.array([
                [d[0], -self.directiony[0]],
                [d[1], -self.directiony[1]]
            ]), 
            np.array(self.verticy - p.position)
        )

        sol: np.ndarray = np.array([solx, soly])

        if ((0 <= solx[0] <= 1) and (0 <= solx[1] <= 1)) or ((0 <= soly[0] <= 1) and (0 <= soly[1] <= 1)):
            return (True, sol)
        else:
            return (False, sol)


if "__main__" == __name__:
    o = Obstacle([[1, 1], [2, 1], [2, 2], [1, 2]])
    print(o.getVerticies())
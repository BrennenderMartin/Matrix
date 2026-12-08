import pygame as pg
import numpy as np
from src.matrix.playermatrix import PlayerMatrix
from src.matrix.obstacle import Obstacle
from src.matrix.data import (
    constants as c,
    colours as co
)

def getMovement(key: pg.key.ScancodeWrapper, p: PlayerMatrix, e: PlayerMatrix) -> None:
    if key[pg.K_a]:
        p.move((-.1, 0))
    elif key[pg.K_d]:
        p.move((.1, 0))
    elif key[pg.K_w]:
        p.move((0, .1))
    elif key[pg.K_s]:
        p.move((0, -.1))

    elif key[pg.K_j]:
        e.move((-.1, 0))
    elif key[pg.K_l]:
        e.move((.1, 0))
    elif key[pg.K_i]:
        e.move((0, .1))
    elif key[pg.K_k]:
        e.move((0, -.1))

def checkCollision(p: PlayerMatrix, e: PlayerMatrix) -> bool:
    collide: int = 0
    for obstacle in c.obstacles: # type: ignore
        if obstacle.checkTwoPlayers(p, e)[0]: # type: ignore
            collide += 1
    return collide != 0

def buildObstacles() -> None:
    Obstacle([[2, 2], [1, 0], [0, 1]])
    Obstacle([[3, 3],[-1, 0],[0, -1]])

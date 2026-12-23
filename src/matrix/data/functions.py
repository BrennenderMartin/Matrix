import pygame as pg
import numpy as np
import random
from src.matrix.playermatrix import PlayerMatrix
from src.matrix.obstacle import Obstacle, Obstacles
from src.matrix.data import (
    constants as c,
    colours as co
)

def getMovement(key: pg.key.ScancodeWrapper, p: PlayerMatrix, e: PlayerMatrix, distance: float = 0.1) -> None:
    if key[pg.K_a]:
        p.move((-distance, 0))
    elif key[pg.K_d]:
        p.move((distance, 0))
    elif key[pg.K_w]:
        p.move((0, distance))
    elif key[pg.K_s]:
        p.move((0, -distance))

    elif key[pg.K_j]:
        e.move((-distance, 0))
    elif key[pg.K_l]:
        e.move((distance, 0))
    elif key[pg.K_i]:
        e.move((0, distance))
    elif key[pg.K_k]:
        e.move((0, -distance))


def checkCollision(os: Obstacles, p: PlayerMatrix, e: PlayerMatrix) -> bool:
    collide: int = 0
    for obstacle in os.obstacles:
        if obstacle.checkTwoPlayers(p, e)[0]:
            collide += 1
    return collide != 0


def buildObstacles(os: Obstacles) -> None:
    #Walls
    os.obstacles.append(Obstacle([[0.1, 0], [-10, 0], [0, 30]]))
    os.obstacles.append(Obstacle([[0, 0.1], [50, 0], [0, -25]]))
    os.obstacles.append(Obstacle([[25, 14.9], [-50, 0], [0, 10]]))
    os.obstacles.append(Obstacle([[24.9, 15], [10, 0], [0, -30]]))

    #Obstacles
    os.obstacles.append(Obstacle([[3, 3], [1, 0], [0, 1]]))
    os.obstacles.append(Obstacle([[4, 4],[-1, 0],[0, -1]]))


    for o in os.obstacles[4:]:
        o.color = pg.Color(f"#ff{hex(random.randint(64, 128))[2:]}ff")


def drawObstacles(os: Obstacles, screen: pg.Surface) -> None:
    for o in os.obstacles:
        o.draw(screen, o.color)

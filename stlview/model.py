from dataclasses import dataclass

@dataclass
class Vertex:
    x: float
    y: float
    z: float

@dataclass
class Face:
    vertices: tuple[int, int, int]

@dataclass
class Model:
    vertices: list[Vertex]
    faces: list[Face]
    filename: str = ""
    format: str = ""
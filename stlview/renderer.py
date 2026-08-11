import math

from .camera import Camera
from .model import Model

def rotate_vertex(x: float, y: float, z: float, camera: Camera) -> tuple[float, float, float]:
    rx = math.radians(camera.rotation_x)
    ry = math.radians(camera.rotation_y)
    rz = math.radians(camera.rotation_z)

    y1 = y * math.cos(rx) - z * math.sin(rx)
    z1 = y * math.sin(rx) + z * math.cos(rx)

    x2 = x * math.cos(ry) + z1 * math.sin(ry)
    z2 = -x * math.sin(ry) + z1 * math.cos(ry)

    x3 = x2 * math.cos(ry) - y1 * math.sin(rz)
    y3 = x2 * math.sin(rz) + y1 * math.cos(rz)

    return x3, y3, z2

def project_vertex(x: float, y: float, z: float, width: int, height: int, camera: Camera) -> tuple[int, int]:
    scale = min(width, height) * 0,4 * camera.zoom

    screen_x = int(width / 2 + x * scale)
    screen_y = int(height / 2 - y * scale)

    return screen_x, screen_y

def transform_model(model: Model, camera: Camera, width: int, height: int) -> list[tuple[int, int]]:
    projected = []

    for vertex in model.vertices:
        x, y, z = rotate_vertex(vertex.x, vertex.y, vertex.z, camera)

        screen_x, screen_y = project_vertex(x, y, z, width, height, camera)
        projected.append((screen_x, screen_y))

    return projected
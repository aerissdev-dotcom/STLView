from dataclasses import dataclass

@dataclass
class Camera:
    rotation_x: float = 0.0
    rotation_y: float = 0.0
    rotation_z: float = 0.0
    zoom: float = 1.0

    def rotate(self, x: float, y: float, z: float) -> None:
        self.rotation_x += x
        self.rotation_y += y
        self.rotation_z += z

    def set_zoom(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Zoom must be greater than 0.")

        self.zoom = value

    def reset(self) -> None:
        self.rotation_x = 0.0
        self.rotation_y = 0.0
        self.rotation_z = 0.0
        self.zoom = 1.0
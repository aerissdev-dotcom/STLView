from pathlib import Path
from .model import Face, Model, Vertex

def load_stl(path: str | Path) -> Model:

    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if path.suffix.lower() != ".stl":
        raise ValueError("Expected an STL file.")

    vertices: list[Vertex] = []
    faces: list[Face] = []

    with open(path, "r", encoding="UTF-8", errors="ignore") as file:
        current_face = list[int] = []
        for line in file:
            line = line.strip()

            if not line.startswith("vertex"):
                continue

            _, x, y, z = line.split()

            vertex = Vertex(float(x), float(y), float(z))
            vertices.append(vertex)

            current_face.append(len(vertices) - 1)

            if len(current_face) == 3:
                current_face = []

    if not faces:
        raise ValueError("STL file contains no triangles")

    return Model(vertices=vertices, faces=faces, filename=path.name, format="STL")



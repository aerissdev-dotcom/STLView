STYLES = {
    "solid": {
        "characters": " .:-=+*#%@",
    },
    "wireframe": {
        "characters": "#"
    },
    "dots": {
        "characters": "."
    }
}

def get_style(name: str) -> dict:
    if name not in STYLES:
        raise ValueError(
            f"Unknown style: {name}. "
            f"Available styles: {', '.join(STYLES)}"
        )
    return STYLES[name]


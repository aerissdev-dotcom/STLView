from pathlib import Path

SUPPORTED_FORMATS = {
    ".txt",
    ".asc"
}

def export_ascii(content: str, path: str | Path) -> None:
    path = Path(path)

    if not path.name:
        raise ValueError("Export path cannot be empty.")

    suffix = path.suffix.lower()

    if suffix not in SUPPORTED_FORMATS:
        supported = ", ".join(sorted(SUPPORTED_FORMATS))
        raise ValueError(
            f"Unsupported export format: {suffix or '(none)'}. "
            f"Available formats: {supported}"
        )

    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        path.write_text(content, encoding="UTF-8")

    except OSError as error:
        raise OSError(f"Could not export ASCII model to '{path}': {error}") from error
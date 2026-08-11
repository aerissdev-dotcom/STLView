import typer
from rich.console import Console

from .camera import Camera
from .loader import load_model
from .styles import get_style
from .logo import show_logo

app = typer.Typer(
    help = "STLView - render STL and OBJ models directly in your terminal."
)
console = Console()

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand is None:
        show_logo()

camera = Camera()
current_model = None
current_style = "solid"

@app.command()
def load(path: str):
    """Load an STL or OBJ model."""

    global current_model

    try:
        current_model = load_model(path)
    except (FileNotFoundError, ValueError, NotImplementedError) as error:
        console.print(f"[bold red]Error: {error}[/bold red]")
        raise typer.Exit(code=1)

    console.print(f"Loaded [bold cyan]{current_model.filename}[/bold cyan]"
                  f"[bold yellow]{current_model.format}[/bold yellow]")


@app.command()
def rotate(x: float, y: float, z: float):
    """Rotate the current model."""

    camera.rotate(x, y, z)

    console.print(f"[bold magenta]Rotation:[/bold magenta] "
               f"[bold cyan]X = {camera.rotation_x:.1f}°[/bold cyan]"
               f"[bold cyan]Y = {camera.rotation_y:.1f}°[/bold cyan]"
               f"[bold cyan]Z = {camera.rotation_z:.1f}°[/bold cyan]"
               )
    
@app.command()
def zoom(value: float):
    """Set the view zoom"""

    try:
        camera.set_zoom(value)
    except ValueError as error:
        console.print(f"[bold red]Error:[/bold red] {error}")
        raise typer.Exit(code=1)

    console.print(f"[bold yellow]Zoom:[/bold yellow] {camera.zoom:.2f}x")

@app.command()
def reset():
    """Reset the camera"""

    camera.reset()
    console.print("[bold green]View reset.[/bold green]")

@app.command()
def style(name: str):
    """Set the rendering style."""
    global current_style

    try:
        get_style(name)
    except ValueError as error:
        console.print(f"[bold red]Error:[/bold red] {error}")
        raise typer.Exit(code=1)

    current_style = name
    console.print(f"[bold cyan]Style:[/bold cyan] {current_style}")

@app.command()
def info():
    """Show information about the loaded model."""

    if current_model is None:
        console.print("[bold yellow]No model loaded.[/bold yellow]")
        raise typer.Exit(code=1)
    
    console.print(f"[bold cyan]File:[/bold cyan]        {current_model.filename}")
    console.print(f"[bold cyan]Format:[/bold cyan]      {current_model.format}")
    console.print(f"[bold cyan]Vertices:[/bold cyan]    {len(current_model.vertices)}")
    console.print(f"[bold cyan]Triangles:[/bold cyan]   {len(current_model.faces)}")

@app.command()
def show():
    """Display the current model."""

    if current_model is None:
        console.print(
            "[bold yellow]No model loaded.[/bold yellow]")
        raise typer.Exit(code=1)

    console.print("[bold red]Renderer is not connected yet.[/bold red]")

@app.command()
def export(path: str):
    """Export the current model."""

    if current_model is None:
        console.print("[bold yellow]No model loaded.[/bold yellow]")
        raise typer.Exit(code = 1)

    console.print(f"[bold red]Export is not implemented yet: [/bold red]{path}")

@app.command()
def version():
    """Show the STLView version."""

    console.print("[bold cyan]STLView 0.1.0[/bold cyan]")

@app.command()
def logo():
    """Show the STLView logo."""
    show_logo()

if __name__ == "__main__":
    app()
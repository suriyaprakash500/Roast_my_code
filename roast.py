# roast.py
import typer
from rich.console import Console
from rich.markdown import Markdown
from roaster_engine import run_linter, generate_roast
from personas import PERSONAS

app = typer.Typer()
console = Console()

@app.command()
def file(
    path: str = typer.Argument(..., help="Path to the python file to roast"),
    persona: str = typer.Option("Disappointed Senior Dev", help=f"Choose a persona: {', '.join(PERSONAS.keys())}")
):
    """
    Roast your code with a specific persona.
    """
    console.print(f"[bold blue]Running linter on {path}...[/bold blue]")
    errors = run_linter(path)
    
    if not errors:
        console.print("[bold green]No errors found! You survive... for now.[/bold green]")
        return

    console.print(f"[bold red]Found {len(errors)} issues. Preparing roast as {persona}...[/bold red]")
    
    roast = generate_roast(path, errors, persona)
    
    console.print("\n[bold yellow]>>> THE ROAST <<<[/bold yellow]\n")
    console.print(Markdown(roast))

if __name__ == "__main__":
    app()

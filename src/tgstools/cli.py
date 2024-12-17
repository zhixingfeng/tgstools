import typer
from tgstools.filter import filter_bam
from tgstools.utils import get_readnames_from_file

# Create a Typer app instance
app = typer.Typer()

# Define the 'filter' subcommand
@app.command(name="filter")
def filter(
    read_names_file: str = typer.Argument(..., help="Path to the file containing read names"),
    input_bam: str = typer.Argument(..., help="Path to the input BAM file"),
    output_bam: str = typer.Argument(..., help="Path to the output filtered BAM file")
):
    """
    Filters the input BAM file based on the read names listed in the provided file.
    
    - `read_names_file`: A text file containing one read name per line.
    - `input_bam`: The input BAM file.
    - `output_bam`: The output BAM file containing only the filtered reads.
    """
    read_names = get_readnames_from_file(read_names_file)
    filter_bam(input_bam, output_bam, read_names)
    typer.echo(f"Filtered BAM file saved as {output_bam}")

# Define an info subcommand that prints basic info about the package
@app.command(name="info")
def info():
    """
    Display information about the tgstools package and its usage.
    """
    typer.echo("tgstools is a tool to work with long-read sequencing data")

# Entry point for the Typer app
if __name__ == "__main__":
    app()

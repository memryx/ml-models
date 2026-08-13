from pathlib import Path
from typing import Annotated

from typer import Exit, Option, Typer, echo

from .._cli import Cache, ModelName, OutputDir

app = Typer(no_args_is_help=True, help="Compile ONNX exports for MemryX MXA.")


@app.command()
def compile(
    model_name: ModelName,
    input_dir: Annotated[
        Path, Option(help="Base directory holding the ONNX to compile; defaults to --output-dir.")
    ] = Path("models"),
    output_dir: OutputDir = Path("models"),
    num_chips: Annotated[int, Option(help="Number of MXA chips to target (1-4+).")] = 4,
    cache: Cache = True,
) -> None:
    """Compile an exported ONNX model into MemryX DFP, writing <output-dir>/<model-name>/**/memryx."""
    from .compile import compile as compile_model

    try:
        compile_model(input_dir / model_name, output_dir / model_name, num_chips=num_chips, cache=cache)
    except Exception as e:
        echo(f"Failed to compile {model_name} to MemryX: {e}", err=True)
        raise Exit(code=1)

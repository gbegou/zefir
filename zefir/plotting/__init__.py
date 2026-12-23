"""
Style of the course figures: colours, fonts, sizes in centimetres, videos.
"""

import shutil
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, ContextManager, Dict, Iterator, NamedTuple, Sequence, Tuple, Union

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from numpy.typing import NDArray

BLUE = "#00509A"
RED = "#C00000"
GREEN = "#00B050"
GREY = "#6B6B6B"

CM = 1 / 2.54
"""One centimetre, in inches."""

COURSE_STYLE: Dict[str, Any] = {
    # Carlito has the same metrics as Calibri, the font of the slides
    "font.family": "sans-serif",
    "font.sans-serif": ["Calibri", "Carlito", "DejaVu Sans"],
    "mathtext.fontset": "stix",
    "legend.frameon": False,
}
"""Matplotlib settings shared by the course figures."""


def course_style(**overrides: Any) -> ContextManager:
    """
    Context manager that applies :data:`COURSE_STYLE`.

    Keyword arguments override a setting, with ``_`` in place of the dot:
    ``course_style(font_size=9)``.
    """
    settings = {
        next((k for k in matplotlib.rcParams if k.replace(".", "_") == name), name): value
        for name, value in overrides.items()
    }
    return plt.rc_context({**COURSE_STYLE, **settings})


_language = "fr"


@contextmanager
def figure_language(language: str) -> Iterator[None]:
    """Language of the figures drawn in the ``with`` block: ``fr`` or ``en``."""
    global _language
    previous, _language = _language, language
    try:
        yield
    finally:
        _language = previous


def tr(french: str, english: str) -> str:
    """Text of a figure, in the current language."""
    return french if _language == "fr" else english


def decimal(text: str) -> str:
    """Number written with a point, with the decimal sign of the language."""
    return text.replace(".", ",") if _language == "fr" else text


def figure_cm(width: float, height: float, **kwargs: Any) -> Figure:
    """New figure with its size in centimetres, as in PowerPoint."""
    kwargs.setdefault("dpi", 300)
    return plt.figure(figsize=(width * CM, height * CM), **kwargs)


def canvas_cm(width: float, height: float) -> Tuple[Figure, Axes]:
    """
    Figure without margins, to draw in centimetres.

    The origin is at the top left, as in PowerPoint: y goes down. The image is
    about 2400 pixels wide, for the thin lines of the meshes.
    """
    fig = figure_cm(width, height, dpi=min(600, max(200, int(2400 / (width * CM)))))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(height, 0))
    ax.axis("off")
    return fig, ax


def sketch(width: float, height: float) -> Tuple[Figure, Axes]:
    """Figure without margins, to draw in centimetres, origin at the bottom left."""
    fig = plt.figure(figsize=(width * CM, height * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def arrow(ax: Axes, a: Sequence[float], b: Sequence[float], c: str = "k", lw: float = 1.0,
          style: str = "-|>", ms: float = 8, z: float = 3) -> None:
    """Arrow from a to b."""
    ax.annotate("", b, a, zorder=z, arrowprops=dict(
        arrowstyle=style, color=c, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=ms))


def wall(ax: Axes, x0: float, x1: float, y: float, side: int = -1, spacing: float = 0.35,
         h: float = 0.28) -> None:
    """Hatched wall, solid below the line (side = -1) or above."""
    ax.plot([x0, x1], [y, y], "k", lw=1.5, zorder=4)
    for x in np.arange(x0, x1 - 0.9 * h, spacing):
        ax.plot([x, x + h], [y + side * h, y] if side < 0 else [y, y + h],
                color="k", lw=0.8)


def draw_mesh(ax: Axes, nodes: NDArray, color: str = "k", lw: float = 0.35, **kwargs: Any) -> None:
    """Lines of a structured mesh, nodes of shape (nj, ni, 2)."""
    x, y = nodes[..., 0], nodes[..., 1]
    ax.plot(x, y, color=color, lw=lw, solid_capstyle="round", **kwargs)
    ax.plot(x.T, y.T, color=color, lw=lw, **kwargs)


class Animation(NamedTuple):
    """A figure and the function that draws one frame."""

    figure: Figure
    draw: Callable[[int], Any]
    frames: int
    fps: int = 25
    hold: float = 2.0
    """Time spent on the final image, in seconds."""
    still: int = -1
    """Frame saved as a PNG: the last one unless another says more in a PDF."""

    def play(self):
        """Animation for an interactive window. Keep a reference to it."""
        from matplotlib.animation import FuncAnimation

        return FuncAnimation(self.figure, self.draw, frames=self.frames,
                             interval=1000 / self.fps, repeat=False)

    def save(self, path: Union[str, Path]) -> None:
        """Write the MP4 video, and one image as a PNG with the same name."""
        from matplotlib.animation import FFMpegWriter

        path = Path(path).with_suffix(".mp4")
        # yuv420p and even sizes: needed by PowerPoint and by browsers
        writer = FFMpegWriter(fps=self.fps, codec="libx264", extra_args=[
            "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart",
            "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2"])
        with plt.rc_context({"animation.ffmpeg_path": find_ffmpeg()}):
            with writer.saving(self.figure, str(path), self.figure.dpi):
                for k in range(self.frames):
                    self.draw(k)
                    writer.grab_frame()
                for _ in range(int(self.hold * self.fps)):
                    writer.grab_frame()
        self.draw(range(self.frames)[self.still])
        self.figure.savefig(path.with_suffix(".png"))


def find_ffmpeg() -> str:
    """Path of ffmpeg: the installed one, or the one of ``imageio-ffmpeg``."""
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg
    except ImportError:
        raise RuntimeError(
            "ffmpeg is needed to write videos: pip install imageio-ffmpeg") from None
    return imageio_ffmpeg.get_ffmpeg_exe()


__all__ = [
    "Animation", "BLUE", "CM", "COURSE_STYLE", "GREEN", "GREY", "RED", "arrow",
    "canvas_cm", "course_style", "decimal", "draw_mesh", "figure_cm", "figure_language",
    "find_ffmpeg", "sketch", "tr", "wall",
]

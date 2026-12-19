"""Mandelbrot kümesini ASCII veya ANSI truecolor olarak çiz."""

from __future__ import annotations

from .mathcore import escape_time, color_for

ASCII_RAMP = " .:-=+*#%@"
PALETTES = ("ocean", "fire", "gray")
MODES = ("auto", "ascii", "ansi")


def _validate(width: int, height: int, max_iter: int) -> None:
    if width < 1 or height < 1:
        raise ValueError("genişlik ve yükseklik en az 1 olmalı")
    if max_iter < 1:
        raise ValueError("max_iter en az 1 olmalı")


def render_ascii(
    width: int,
    height: int,
    center: tuple[float, float] = (-0.5, 0.0),
    span: float = 3.0,
    max_iter: int = 100,
    invert: bool = False,
) -> list[str]:
    """Karakter yoğunluğuyla çizim. Karakterler 2:1 en-boy oranlı sayılır."""
    _validate(width, height, max_iter)
    if span <= 0:
        raise ValueError("span pozitif olmalı")
    cx, cy = center
    pixel = span / width
    vertical_pixel = pixel * 2.0  # karakterler yataydan ~2 kat uzun

    lines: list[str] = []
    for row in range(height):
        y = cy + (height * vertical_pixel) / 2 - (row + 0.5) * vertical_pixel
        chars: list[str] = []
        for col in range(width):
            x = cx - span / 2 + (col + 0.5) * pixel
            iterations = escape_time(complex(x, y), max_iter)
            shade = iterations / max_iter
            if invert:
                shade = 1.0 - shade
            index = int(shade * (len(ASCII_RAMP) - 1))
            chars.append(ASCII_RAMP[max(0, min(len(ASCII_RAMP) - 1, index))])
        lines.append("".join(chars))
    return lines


def render_ansi(
    width: int,
    height: int,
    center: tuple[float, float] = (-0.5, 0.0),
    span: float = 3.0,
    max_iter: int = 100,
    palette: str = "ocean",
) -> list[str]:
    """Yarım blok karakterleriyle (▀) piksel başına 2 dikey çözünürlük."""
    _validate(width, height, max_iter)
    if span <= 0:
        raise ValueError("span pozitif olmalı")
    if palette not in PALETTES:
        raise ValueError(f"bilinmeyen palet: {palette}")

    cx, cy = center
    pixel = span / width
    vertical_pixel = pixel
    pixel_height = height * 2

    lines: list[str] = []
    for row in range(height):
        cells: list[str] = []
        for col in range(width):
            x = cx - span / 2 + (col + 0.5) * pixel
            y_top = cy + (pixel_height * vertical_pixel) / 2 - (2 * row + 0.5) * vertical_pixel
            y_bottom = y_top - vertical_pixel

            top = escape_time(complex(x, y_top), max_iter)
            bottom = escape_time(complex(x, y_bottom), max_iter)
            r1, g1, b1 = color_for(top, max_iter, palette)
            r2, g2, b2 = color_for(bottom, max_iter, palette)
            cells.append(f"\x1b[38;2;{r1};{g1};{b1}m\x1b[48;2;{r2};{g2};{b2}m▀")
        lines.append("".join(cells) + "\x1b[0m")
    return lines

"""Mandelbrot kümesi matematiği — bağımlılıksız.

z_{n+1} = z_n^2 + c, z_0 = 0. |z| > 2 olduğu anda nokta "kaçmış" sayılır;
kaçmadan önceki adım sayısı (escape time) görüntünün rengini belirler.
"""

from __future__ import annotations

ESCAPE_RADIUS = 2.0


def escape_time(c: complex, max_iter: int = 100) -> int:
    """c noktası için |z| > 2 olana kadar geçen adım sayısı.

    `max_iter` adımda kaçmazsa kümenin içinde sayılır ve `max_iter` döner.
    """
    if max_iter <= 0:
        raise ValueError("max_iter pozitif olmalı")

    z = 0j
    for index in range(max_iter):
        z = z * z + c
        if z.real * z.real + z.imag * z.imag > ESCAPE_RADIUS * ESCAPE_RADIUS:
            return index
    return max_iter


def hsv_to_rgb(hue: float, saturation: float, value: float) -> tuple[int, int, int]:
    """HSB/HSV → 0-255 RGB. hue: 0-360, saturation/value: 0-1."""
    hue = hue % 360.0
    saturation = max(0.0, min(1.0, saturation))
    value = max(0.0, min(1.0, value))

    chroma = value * saturation
    x = chroma * (1 - abs((hue / 60.0) % 2 - 1))
    match = value - chroma
    if hue < 60:
        rgb = (chroma, x, 0)
    elif hue < 120:
        rgb = (x, chroma, 0)
    elif hue < 180:
        rgb = (0, chroma, x)
    elif hue < 240:
        rgb = (0, x, chroma)
    elif hue < 300:
        rgb = (x, 0, chroma)
    else:
        rgb = (chroma, 0, x)
    return tuple(int(round((component + match) * 255)) for component in rgb)  # type: ignore[return-value]


def color_for(iterations: int, max_iter: int, palette: str = "ocean") -> tuple[int, int, int]:
    """Yineleme sayısını RGB'ye çevir. Küme içi (max_iter) siyahtır."""
    if iterations >= max_iter:
        return (0, 0, 0)

    ratio = iterations / max_iter
    if palette == "fire":
        hue = 60.0 * ratio  # kırmızı → sarı
        return hsv_to_rgb(hue, 1.0, 0.4 + 0.6 * ratio)
    if palette == "gray":
        level = int(40 + 215 * ratio)
        return (level, level, level)
    # ocean (varsayılan): mavi → camgöbeği
    hue = 190.0 + 120.0 * ratio
    return hsv_to_rgb(hue, 1.0, 0.45 + 0.55 * ratio)

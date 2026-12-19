"""mandel komut satırı."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .render import ASCII_RAMP, MODES, PALETTES, render_ansi, render_ascii


def _parse_center(value: str) -> tuple[float, float]:
    parts = value.replace(" ", "").split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("merkez 'x,y' biçiminde olmalı (ör. -0.5,0)")
    try:
        return float(parts[0]), float(parts[1])
    except ValueError:
        raise argparse.ArgumentTypeError(f"geçersiz merkez: {value!r}") from None


def cmd_render(args: argparse.Namespace) -> int:
    mode = args.mode
    if mode == "auto":
        mode = "ansi" if sys.stdout.isatty() else "ascii"

    try:
        if mode == "ascii":
            lines = render_ascii(
                args.width,
                args.height,
                center=args.center,
                span=args.span,
                max_iter=args.max_iter,
                invert=args.invert,
            )
        else:
            lines = render_ansi(
                args.width,
                args.height,
                center=args.center,
                span=args.span,
                max_iter=args.max_iter,
                palette=args.palette,
            )
    except ValueError as exc:
        print(f"mandel: {exc}", file=sys.stderr)
        return 2

    print("\n".join(lines))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mandel",
        description="Mandelbrot kümesini terminalde çiz (ANSI truecolor / ASCII).",
    )
    parser.add_argument("--version", action="version", version=f"mandel {__version__}")
    parser.add_argument("--width", type=int, default=100, help="karakter genişliği")
    parser.add_argument("--height", type=int, default=40, help="karakter yüksekliği")
    parser.add_argument("--center", type=_parse_center, default=(-0.5, 0.0), help="merkez 'x,y'")
    parser.add_argument("--span", type=float, default=3.0, help="görünen x aralığı")
    parser.add_argument("--max-iter", type=int, default=100, help="kaçış için en çok yineleme")
    parser.add_argument("--mode", choices=MODES, default="auto", help="auto | ascii | ansi")
    parser.add_argument("--palette", choices=PALETTES, default="ocean", help="ANSI paleti")
    parser.add_argument("--invert", action="store_true", help="ASCII parlaklığını ters çevir")
    parser.set_defaults(func=cmd_render)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    raw = list(sys.argv[1:] if argv is None else argv)
    # argparse, '-0.5,0' gibi değerleri seçenek sanmasın diye birleştir
    merged: list[str] = []
    index = 0
    while index < len(raw):
        if raw[index] == "--center" and index + 1 < len(raw):
            merged.append("--center=" + raw[index + 1])
            index += 2
        else:
            merged.append(raw[index])
            index += 1
    args = parser.parse_args(merged)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

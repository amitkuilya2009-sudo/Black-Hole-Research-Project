"""Entry point for the Schwarzschild Black Hole Explorer & Raytracer."""

from __future__ import annotations

import sys

from black_hole.app import launch_gui
from black_hole.render import build_parser, run_animate, run_render


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command in (None, "gui"):
        launch_gui()
        return 0
    if args.command == "render":
        run_render(args)
        return 0
    if args.command == "animate":
        run_animate(args)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Launch the official napari-spatialdata interface with stable app options."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", default="SpatialData 0.8.0")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--auto-add-first", action="store_true")
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    if args.demo and args.paths:
        parser.error("--demo cannot be combined with paths")
    if not args.demo and not args.paths:
        parser.error("provide at least one SpatialData Zarr path or use --demo")
    return args


def main() -> None:
    args = parse_args()

    import napari
    import spatialdata as sd
    from napari_spatialdata import Interactive

    if args.demo:
        sdatas = [sd.datasets.blobs(length=128, n_points=100, n_shapes=5, n_channels=2)]
    else:
        sdatas = [sd.SpatialData.read(path.resolve()) for path in args.paths]

    interactive = Interactive(sdata=sdatas, headless=True)
    viewer = napari.current_viewer()
    if viewer is None:
        raise RuntimeError("napari viewer was not created")
    viewer.title = args.title

    if args.demo or args.auto_add_first:
        first = sdatas[0]
        if first.images:
            first_image = next(iter(first.images))
            interactive.add_element(first_image, "global", view_element_system=True)

    napari.run()


if __name__ == "__main__":
    main()

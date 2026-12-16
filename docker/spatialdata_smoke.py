#!/usr/bin/env python3
"""Offline smoke paths for the TAFFISH SpatialData image."""

from __future__ import annotations

import argparse
import importlib.metadata as metadata
import json
import os
import tempfile
import platform
from pathlib import Path


EXPECTED_VERSION = "0.9.0"
EXPECTED_GUI_VERSIONS = {
    "napari": "0.8.0",
    "napari-spatialdata": "0.7.2",
    "spatialdata-io": "0.7.1",
    "spatialdata-plot": "0.4.1",
}


def check_identity() -> None:
    import anndata  # noqa: F401
    import annsel  # noqa: F401
    import click  # noqa: F401
    import dask  # noqa: F401
    import dask_image  # noqa: F401
    import datashader  # noqa: F401
    import distributed  # noqa: F401
    import fsspec  # noqa: F401
    import geopandas  # noqa: F401
    import multiscale_spatial_image  # noqa: F401
    import networkx  # noqa: F401
    import numba  # noqa: F401
    import numpy  # noqa: F401
    import ome_zarr  # noqa: F401
    import pandas  # noqa: F401
    import pooch  # noqa: F401
    import pyarrow  # noqa: F401
    import rich  # noqa: F401
    import s3fs  # noqa: F401
    import scipy  # noqa: F401
    from scverse_misc.datasets import parse_registry, fetch  # noqa: F401
    import shapely  # noqa: F401
    import skimage  # noqa: F401
    import spatial_image  # noqa: F401
    import spatialdata
    import upath  # noqa: F401
    import xarray  # noqa: F401
    import xrspatial  # noqa: F401
    import zarr  # noqa: F401

    if platform.machine() == "x86_64":
        import numba.np.ufunc.tbbpool  # noqa: F401

    assert metadata.version("spatialdata") == EXPECTED_VERSION
    assert spatialdata.__version__ == EXPECTED_VERSION
    import napari  # noqa: F401
    import napari_spatialdata  # noqa: F401
    import qtpy
    import spatialdata_io  # noqa: F401
    import spatialdata_plot  # noqa: F401

    for package, expected in EXPECTED_GUI_VERSIONS.items():
        assert metadata.version(package) == expected, package
    assert qtpy.API_NAME == "PyQt6", qtpy.API_NAME
    print(f"spatialdata={EXPECTED_VERSION}")


def build_fixture():
    import spatialdata as sd

    sdata = sd.datasets.blobs(length=48, n_points=24, n_shapes=3, n_channels=2)
    assert sdata.images
    assert sdata.labels
    assert sdata.points
    assert sdata.shapes
    assert sdata.tables
    return sdata


def write_fixture(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    build_fixture().write(output)


def check_roundtrip(output: Path) -> None:
    import spatialdata as sd

    build = build_fixture()
    build.write(output, convert_table_strings_to_categoricals=False)
    restored = sd.SpatialData.read(output)
    counts = {
        "images": len(restored.images),
        "labels": len(restored.labels),
        "points": len(restored.points),
        "shapes": len(restored.shapes),
        "tables": len(restored.tables),
    }
    assert all(value > 0 for value in counts.values()), counts
    assert restored.is_backed()
    assert (output / "zarr.json").is_file()
    assert list(restored.tables) == list(build.tables)
    for key in build.tables:
        table = restored.tables[key]
        assert table.obs_names.equals(build.tables[key].obs_names)
        assert table.var_names.equals(build.tables[key].var_names)
    for key in build.points:
        assert list(restored.points[key].columns) == list(build.points[key].columns)
    summary = output.parent / "roundtrip.json"
    summary.write_text(json.dumps({"spatialdata": EXPECTED_VERSION, **counts}, sort_keys=True) + "\n")
    print(summary)


def check_operations(output: Path) -> None:
    import numpy as np
    import spatialdata as sd

    sdata = build_fixture()
    import pandas as pd
    source = pd.DataFrame({"item": [3, 2], "y": [0., 3.], "x": [1., 4.], "group": [8, 9]})
    parsed = sd.models.PointsModel.parse(source)
    assert list(parsed.columns) == list(source.columns)
    extent = sd.get_extent(sdata, coordinate_system="global", exact=True)
    assert set(extent) == {"x", "y"}, extent
    queried = sd.bounding_box_query(
        sdata,
        axes=("x", "y"),
        min_coordinate=[0, 0],
        max_coordinate=[24, 24],
        target_coordinate_system="global",
        filter_table=False,
    )
    assert queried.images or queried.labels or queried.points or queried.shapes
    query_elements = sum(
        len(elements)
        for elements in (
            queried.images,
            queried.labels,
            queried.points,
            queried.shapes,
            queried.tables,
        )
    )
    assert query_elements > 0
    raster = sd.rasterize(
        sdata["blobs_points"],
        axes=("x", "y"),
        min_coordinate=[0, 0],
        max_coordinate=[48, 48],
        target_coordinate_system="global",
        target_width=16,
    )
    values = np.asarray(raster.compute())
    assert values.shape[-2:] == (16, 16), values.shape
    assert float(values.sum()) > 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(
            {
                "spatialdata": EXPECTED_VERSION,
                "query_elements": query_elements,
                "raster_shape": list(values.shape),
                "raster_sum": float(values.sum()),
            },
            sort_keys=True,
        )
        + "\n"
    )
    print(output)


def check_gui_export(output: Path) -> None:
    import imageio.v3 as iio
    import napari
    import numpy as np
    from napari_spatialdata import Interactive
    from qtpy.QtWidgets import QApplication

    sdata = build_fixture()
    interactive = Interactive(sdata=sdata, headless=True)
    viewer = napari.current_viewer()
    assert viewer is not None
    viewer.title = "SpatialData GUI export smoke"
    first_image = next(iter(sdata.images))
    interactive.add_element(first_image, "global", view_element_system=True)
    viewer.reset_view()
    for _ in range(5):
        QApplication.processEvents()
    screenshot = viewer.screenshot(canvas_only=False, flash=False)
    assert screenshot.ndim == 3 and screenshot.shape[0] >= 400, screenshot.shape
    assert screenshot.shape[1] >= 400, screenshot.shape
    assert float(np.asarray(screenshot).std()) > 0
    output.parent.mkdir(parents=True, exist_ok=True)
    iio.imwrite(output, screenshot)
    viewer.close()
    assert output.stat().st_size > 10_000
    print(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "mode", choices=("identity", "fixture", "roundtrip", "operations", "gui-export")
    )
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    if args.mode != "identity" and args.output is None:
        parser.error(f"{args.mode} requires an output path")
    return args


def main() -> None:
    args = parse_args()
    if args.mode == "identity":
        check_identity()
    elif args.mode == "fixture":
        write_fixture(args.output)
    elif args.mode == "roundtrip":
        check_roundtrip(args.output)
    elif args.mode == "operations":
        check_operations(args.output)
    elif args.mode == "gui-export":
        check_gui_export(args.output)


if __name__ == "__main__":
    # Napari can persist preferences even for off-screen screenshots.
    with tempfile.TemporaryDirectory(prefix="spatialdata-smoke-") as private:
        os.environ.update(XDG_CONFIG_HOME=private, XDG_CACHE_HOME=private,
                          MPLCONFIGDIR=f"{private}/mpl", NUMBA_CACHE_DIR=f"{private}/numba",
                          NAPARI_CONFIG=f"{private}/settings.yaml")
        main()

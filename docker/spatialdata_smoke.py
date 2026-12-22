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


EXPECTED_VERSION = "0.9.1"
EXPECTED_GUI_VERSIONS = {
    "pims": "0.7",
    "napari": "0.8.0",
    "napari-spatialdata": "0.7.5",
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
    import spatialdata.io  # noqa: F401
    import spatialdata_io
    import spatialdata_plot  # noqa: F401

    for package, expected in EXPECTED_GUI_VERSIONS.items():
        assert metadata.version(package) == expected, package
    assert qtpy.API_NAME == "PyQt6", qtpy.API_NAME
    # Lazy IO exports can hide broken reader dependencies from pip check.
    from PIL import Image
    from spatialdata.transformations import get_transformation

    with tempfile.TemporaryDirectory(prefix="spatialdata-io-") as work:
        image = Path(work) / "rgb.png"
        store = Path(work) / "test.zarr"
        rgb = numpy.arange(5 * 11 * 3, dtype=numpy.uint8).reshape(5, 11, 3)
        Image.fromarray(rgb).save(image)
        spatialdata_io.generic_to_zarr(image, store, data_axes="yxc", coordinate_system="panel")
        restored = spatialdata.SpatialData.read(store).images["rgb"]
        assert restored.dims == ("c", "y", "x")
        assert set(get_transformation(restored, get_all=True)) == {"panel"}
        numpy.testing.assert_array_equal(restored.values, rgb.transpose(2, 0, 1))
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
    labels = sd.models.Labels2DModel.parse(np.array([[0, 7], [7, 7]], dtype=np.uint16))
    centers = sd.get_centroids(labels, return_area=True).compute()
    assert centers.index.tolist() == [7] and centers.loc[7, "area"] == 3, centers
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
    worker = interactive._sdata_widget.worker_thread
    try:
        viewer.title = "SpatialData GUI export smoke"

        def add_and_wait(name: str):
            # Plugin loading is asynchronous. A second request can be dropped
            # while the first layer is still loading.
            import time
            from qtpy.QtTest import QTest

            interactive.add_element(name, "global", view_element_system=True)
            deadline = time.monotonic() + 30
            while time.monotonic() < deadline:
                QTest.qWait(25)
                layer = interactive.get_layer(name)
                if layer is not None and not worker.isRunning():
                    return layer
            raise TimeoutError(f"Timed out loading {name}")

        add_and_wait("blobs_image")
        labels = add_and_wait("blobs_labels")
        # Exercise the View panel's table lookup with the pinned AnnData version.
        from napari_spatialdata._widgets import AListWidget
        table = sdata.tables["table"]
        (variables,) = [
            w for w in QApplication.allWidgets()
            if isinstance(w, AListWidget) and w._attr == "var" and w.count()
        ]
        for name in ("channel_0_sum", "channel_1_sum"):
            variables._onAction((name,))
            assert variables.model.color_by == name
            expected = table.X[:, [table.var_names.get_loc(name)]].toarray().ravel()
            observed = labels.features.set_index("index").loc[table.obs["instance_id"], name]
            np.testing.assert_array_equal(observed.to_numpy(), expected)
        viewer.reset_view()
        for _ in range(5):
            QApplication.processEvents()
        screenshot = viewer.screenshot(canvas_only=False, flash=False)
        assert screenshot.ndim == 3 and screenshot.shape[0] >= 400, screenshot.shape
        assert screenshot.shape[1] >= 400, screenshot.shape
        assert float(np.asarray(screenshot).std()) > 0
        output.parent.mkdir(parents=True, exist_ok=True)
        iio.imwrite(output, screenshot)
    finally:
        if worker.isRunning():
            worker.requestInterruption()
            worker.wait(5_000)
        viewer.close()
        QApplication.processEvents()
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

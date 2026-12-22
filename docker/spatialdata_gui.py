#!/usr/bin/env python3
"""Launch the official napari-spatialdata interface with stable app options."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", default="SpatialData 0.9.1")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--auto-add-first", action="store_true")
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    if args.demo and args.paths:
        parser.error("--demo cannot be combined with paths")
    if not args.demo and not args.paths:
        parser.error("provide at least one SpatialData Zarr path or use --demo")
    return args


def add_first_image(interactive, viewer, stores) -> None:
    """Bind the first image to store zero before reporting readiness."""
    from napari.utils.notifications import show_info
    from spatialdata.transformations import get_transformation

    first = stores[0]
    if not first.images:
        show_info("The first store has no images. Select an element manually.")
        return

    name = next(iter(first.images))
    alternative = "Open the first store alone without --auto-add-first and select the element manually."
    if "global" not in get_transformation(first.images[name], get_all=True):
        raise ValueError(f"--auto-add-first needs the first image in global coordinates. {alternative}")

    # Interactive.add_element resolves duplicate names to the last matching
    # store. Use the pinned plugin's actual element list and image loader.
    interactive.switch_coordinate_system("global")
    panel = interactive._sdata_widget
    elements = panel.elements_widget._elements or {}
    # A real name such as slide_0 can collide with a generated display
    # name. In that case the plugin dictionary drops one of the entries.
    count = sum(
        1 for store in stores
        for _ in store.filter_by_coordinate_system("global")._gen_elements()
    )
    keys = [
        key for key, item in elements.items()
        if item["sdata_index"] == 0 and item["element_type"] == "images"
        and item["original_name"] == name
    ]
    if len(elements) != count or len(keys) != 1:
        raise ValueError(f"Ambiguous --auto-add-first element names. {alternative}")

    key = keys[0]
    layer = panel.viewer_model.get_sdata_image(first, key, "global", key != name)
    if layer.metadata.get("sdata") is not first or layer.metadata.get("name") != name:
        raise ValueError(f"Cannot verify --auto-add-first image source. {alternative}")
    viewer.add_layer(layer)
    if len(viewer.layers) != 1 or viewer.layers[0] is not layer or layer.name != key:
        raise ValueError(f"Cannot verify --auto-add-first layer. {alternative}")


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

    if args.demo or args.auto_add_first:
        try:
            add_first_image(interactive, viewer, sdatas)
        except Exception:
            viewer.close()
            raise

    # Stack the two plugin panels as tabs. Five vertically stacked docks
    # on the left can exceed the desktop even at the default resolution.
    from qtpy.QtCore import Qt, QTimer
    from qtpy.QtWidgets import QApplication, QDockWidget, QMainWindow

    for window in QApplication.topLevelWidgets():
        if not isinstance(window, QMainWindow):
            continue
        docks = {dock.windowTitle(): dock for dock in window.findChildren(QDockWidget)}
        spatial = docks.get("SpatialData")
        view = docks.get("View (napari-spatialdata)")
        if spatial is not None and view is not None:
            window.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, spatial)
            window.tabifyDockWidget(view, spatial)
            spatial.raise_()

    def initialized():
        import os

        viewer.title = args.title
        # The managed session must not size a transient window while napari
        # restores its layout. Direct launcher calls need no handshake.
        marker = os.environ.get("SPATIALDATA_GUI_INITIALIZED")
        if marker:
            Path(marker).touch(mode=0o600, exist_ok=False)

    QTimer.singleShot(0, initialized)
    napari.run()


if __name__ == "__main__":
    main()

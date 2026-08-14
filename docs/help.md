spatialdata 0.8.0-r1

Purpose:
  Work with multimodal spatial-omics data through SpatialData, its official
  IO and plotting packages, and the napari-spatialdata graphical interface.

Usage:
  taf-spatialdata -- --help
  taf-spatialdata python -m spatialdata peek STORE.zarr
  taf-spatialdata python analysis.py
  taf-spatialdata spatialdata-gui [GUI_OPTIONS] -- STORE.zarr
  taf-spatialdata spatialdata-gui [GUI_OPTIONS] --demo

Open the GUI locally:
  TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
    taf-spatialdata spatialdata-gui --host-port 8765 -- STORE.zarr
  Wait for "SpatialData GUI is ready", then open the printed browser URL.
  Press Ctrl-C in the same terminal to stop the GUI and its child services.

GUI options:
  --demo              Open generated example data; no input store is needed.
  --auto-add-first    Display the first image layer immediately.
  --title TEXT        Set the napari window title.
  --geometry WxH      Set virtual desktop size; default 1440x900.
  --port PORT         Set container noVNC HTTP port; default 5801.
  --host-port PORT    Print the host-side mapped port in the browser URL.
  --password PASS     Require a VNC password; it does not provide TLS.
  --startup-timeout S Set GUI readiness timeout; default 90 seconds.
  spatialdata-gui --help lists every GUI and noVNC option.

Packaged commands:
  python -m spatialdata  Upstream CLI; currently provides peek.
  spatialdata-gui        Managed Napari, Xvfb, VNC, and noVNC session.
  python                 SpatialData, spatialdata-io, and plotting runtime.

Inputs:
  STORE.zarr          Complete SpatialData Zarr v3 directory.
  analysis.py         Python script using the packaged ecosystem.
  The GUI accepts one or more stores after --, or --demo instead.

Key outputs:
  peek                Structural summary on standard output; changes no data.
  SpatialData.write() Zarr store written to the path selected by your script.
  GUI exports         Napari screenshots or layer data saved through its UI.

Paths with spaces:
  Preserve literal quotes through automatic command mode:
  taf-spatialdata python "'scripts/spatial analysis.py'"
  taf-spatialdata spatialdata-gui -- "'data/sample store.zarr'"

Platform and resources:
  Native linux/amd64 and linux/arm64 images are provided. The GUI uses
  software rendering and can be slow over emulation or remote connections.
  Large lazy arrays still need memory and temporary disk when materialized.
  HTTP/S3 stores need backend network permission and user credentials.

Security and remote use:
  Keep the host port bound to 127.0.0.1. On a remote host, use the SSH tunnel
  printed at startup. Set --password if the service is exposed more broadly.
  The startup output shows the browser URL, SSH pattern, Ctrl-C action, and
  temporary internal log directory before any long-running child starts.

Boundaries:
  Torch/GPU acceleration, Jupyter services, external datasets, and private
  object-store credentials are not included. Smoke uses tiny synthetic data;
  it does not establish correctness or performance for a biological study.

Detailed documentation:
  https://github.com/taffish/spatialdata
  https://spatialdata.scverse.org/en/stable/

Wrapper options:
  taf-spatialdata --help       Show this TAFFISH help.
  taf-spatialdata --version    Show TAFFISH wrapper version.
  taf-spatialdata --compile    Print generated shell code.
  taf-spatialdata -- --help    Pass --help to python -m spatialdata.

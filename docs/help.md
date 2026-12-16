spatialdata 0.9.0-r1

Purpose:
  Inspect a SpatialData Zarr store, run a Python script or view layers in napari.

Usage:
  taf-spatialdata python -m spatialdata peek STORE.zarr [TYPE ...]
  taf-spatialdata spatialdata-gui [OPTIONS] -- STORE.zarr [STORE.zarr ...]
  taf-spatialdata spatialdata-gui [OPTIONS] --demo
  taf-spatialdata spatialdata view STORE.zarr [STORE.zarr ...]
  taf-spatialdata python analysis.py
  taf-spatialdata python - < analysis.py

Common tasks:
  taf-spatialdata python -m spatialdata peek sample.zarr
  taf-spatialdata python -m spatialdata peek sample.zarr images
  taf-spatialdata python -m spatialdata peek sample.zarr images labels
  taf-spatialdata python -m spatialdata peek "'data/my sample.zarr'"
  taf-spatialdata python "'scripts/inspect store.py'"

Required inputs:
  Use a complete local SpatialData Zarr directory or a trusted Python file
  under the mounted project. The managed viewer needs v3 stores (zarr.json)
  after one -- or --demo alone. Quote each path with spaces separately
  as shown above. Native view needs a configured graphical display.

Common options:
  peek accepts images, labels, points, shapes and table. Pass each type
  as a separate word. Omit all types for the full summary.
  --demo              Open generated example data offline.
  --auto-add-first    Show the first image in global coordinates, if present.
  --geometry WxH      Desktop size (1440x900; 1200x768 to 3840x2160).
  --port PORT         HTTP listener (5801); keep VNC private (5901).
  --host-port PORT    Change the printed URL only, not the port mapping.
  --startup-timeout S Wait 1 to 300 seconds for readiness (default 90).

Key outputs:
  Read the group headings in the summary. The list at the end names
  elements left in the store. In 0.9.0, table can leave tables unloaded
  on a v3 store. Omit the filters to see Tables. Check for an error on
  stdout even after exit code zero. Verify the store path and metadata.
  Save GUI exports and script outputs to new paths in the mounted project.
  Temporary desktop files are not persistent storage.

Backend-specific use:
  Docker:
    TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
      taf-spatialdata spatialdata-gui --host-port 8765 --demo
  Podman:
    TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
      taf-spatialdata spatialdata-gui --host-port 8765 --demo
  Apptainer (host network):
    taf-spatialdata spatialdata-gui --bind-address 127.0.0.1 --port 8765 --demo

Immediate notes:
  Select the matching backend first. Replace --demo with -- sample.zarr.
  Wait for "ready;" and open the printed URL. For a remote server, first run
  ssh -N -L 8765:127.0.0.1:8765 user@server on your own computer.
  No TLS or default password. Use trusted loopback only. Press Ctrl-C in the
  launching terminal to stop; closing the browser tab does not stop the GUI.

More help:
  taf-spatialdata python -m spatialdata peek --help
  taf-spatialdata spatialdata-gui --help
  taf-spatialdata spatialdata view --help  (native display; -h is headless)
  https://github.com/taffish/spatialdata#readme

Wrapper options:
  taf-spatialdata --help       Show this TAFFISH help.
  taf-spatialdata --version    Show the wrapper version.
  taf-spatialdata --compile    Print the generated wrapper shell.
  taf-spatialdata -- --help    Show upstream module help.

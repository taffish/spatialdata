spatialdata 0.9.1-r1
Inspect local Zarr stores, run Python scripts or view layers in napari.

Usage:
  taf-spatialdata python -m spatialdata peek STORE.zarr [TYPE ...]
  taf-spatialdata spatialdata-gui [OPTIONS] -- STORE.zarr [STORE.zarr ...]
  taf-spatialdata spatialdata-gui [OPTIONS] --demo
  taf-spatialdata spatialdata view STORE.zarr [STORE.zarr ...]
  taf-spatialdata python analysis.py
  taf-spatialdata python - < analysis.py

Examples:
  taf-spatialdata python -m spatialdata peek sample.zarr
  taf-spatialdata python -m spatialdata peek sample.zarr images labels
  taf-spatialdata python -m spatialdata peek "'data/my sample.zarr'"
  taf-spatialdata python "'scripts/inspect store.py'"
  taf-spatialdata python -m spatialdata_io generic --help

Inputs and results
  Use complete local stores or trusted scripts in the mounted project.
  Quote each path with spaces as shown. Give peek an explicit nonempty
  path and verify the printed path. An empty string can select the current
  directory. Omitting the path can read a store called False and exit 0.
  Missing paths can exit 1. Empty or damaged stores can print errors on
  stdout yet exit 0. Verify metadata, both streams and group headings.
  peek accepts images labels points shapes table. The final list shows
  excluded elements. On v3, table can omit tables even with other types.
  Omit all filters and confirm a Tables heading or read the keys in Python.
  generic can append to an existing store. Use fresh outputs and verify
  image axes and values after reopening. Desktop scratch is temporary.

Viewing and saving
  Give the managed viewer v3 stores (zarr.json) after one -- or use
  --demo alone for generated offline data. --auto-add-first selects the
  first image of the first store even for shared names. If that store
  lacks images, no layer loads. A non-global first image or a display
  name collision stops automatic loading.
  Even in manual mode slide_0 can hide a generated name. The native plugin's
  add_element can take the last match by name, even across types. Open one
  store at a time without the flag. Check the coordinate system and source.
  Wait for each layer. Requests during loading can be ignored. Check and retry.
  In View, double-click a Vars row, wait and verify Color by. A highlighted
  row can still show the old channel. Double-click again and recheck.
  spatialdata view on a file, even with -h, can report an error on stderr
  and exit 0 without a viewer. Use complete directories and check layers.
  -h and --headless need a display and can abort without one (134). Use a
  configured display or the managed desktop. Use --help for help. Even bad
  view arguments can create ~/.config/matplotlib. Use a private HOME.
  Avoid Annotation Save on writable originals. Confirming a change to only
  the table or shape name can delete the old object and leave the new one
  in memory, losing data or breaking links. Changing both or neither may
  also fail to persist edits. Cancel or decline. Back up the whole store.
  Mount inputs separately read-only. Test only on disposable copies.
  Reopen independently and verify geometry, values and table references.

Desktop options
  --geometry WxH      Desktop size (1440x900, range 1200x768 to 3840x2160).
  --port PORT         HTTP listener (5801). Keep VNC private (5901).
  --host-port PORT    Change only the printed URL. Map ports as below.
  --startup-timeout S Wait 1 to 300 seconds for readiness (default 90).

Select the matching backend first. Replace --demo with -- sample.zarr.
  Docker
    TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
      taf-spatialdata spatialdata-gui --host-port 8765 --demo
  Podman
    TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
      taf-spatialdata spatialdata-gui --host-port 8765 --demo
  Apptainer (host network)
    taf-spatialdata spatialdata-gui --bind-address 127.0.0.1 --port 8765 --demo
  Wait for "ready;" and open the printed URL. For a remote server, first run
  ssh -N -L 8765:127.0.0.1:8765 user@server on your own computer.
  No TLS or default password. Use trusted loopback and SSH. Legacy --password
  can enter TAFFISH history even on failure. Set TAF_HISTORY_MODE=off first.
  Shell history and process arguments can still expose passwords.
  Collapse the noVNC sidebar if it blocks the layer eye. Try 1440x900.
  Save Screenshot with Viewer includes controls. Use a fresh project PNG.
  Press Ctrl-C in the launching terminal to stop. Closing the tab leaves it running.

Help
  taf-spatialdata python -m spatialdata peek --help
  taf-spatialdata spatialdata-gui --help
  taf-spatialdata spatialdata view --help  (-h selects headless mode)
  https://github.com/taffish/spatialdata#readme
  taf-spatialdata --help       Show this TAFFISH help.
  taf-spatialdata --version    Show the wrapper version.
  taf-spatialdata --compile    Print the generated wrapper shell.
  taf-spatialdata -- --help    Show upstream module help.
  With no arguments or only --, the module prints usage to stderr and
  exits 2. Use -- --help for a successful help request.

# spatialdata

`spatialdata` packages the official SpatialData 0.8.0 ecosystem for TAFFISH:
the core data framework, `spatialdata-io`, `spatialdata-plot`, and the
`napari-spatialdata` graphical interface.

Package identity:

- name: `spatialdata`
- command: `taf-spatialdata`
- kind: `tool`
- version: `0.8.0-r1`
- image: `ghcr.io/taffish/spatialdata:0.8.0-r1`
- platforms: native `linux/amd64` and `linux/arm64`
- app license: Apache-2.0
- upstream: [scverse/spatialdata v0.8.0](https://github.com/scverse/spatialdata/releases/tag/v0.8.0)

## What This App Packages

SpatialData represents images, labels, points, shapes, and AnnData-backed
tables in shared coordinate systems and serializes them as OME-NGFF/Zarr. The
packaged ecosystem also supplies vendor and generic readers, plotting, and the
official Napari plugin for interactive exploration and annotation.

The upstream core wheel has no `spatialdata` console script; its CLI is
`python -m spatialdata`, currently with the `peek` subcommand. This remains the
default thin TAFFISH entry. The app adds only one stable service helper,
`spatialdata-gui`, because a browser-accessible GUI requires coordinated Xvfb,
window-manager, VNC, noVNC, readiness, and signal cleanup.

The official `spatialdata[extra]` dependency group points to
`napari-spatialdata[all]`, `spatialdata-io`, and `spatialdata-plot`. Those
capabilities are therefore part of this app rather than undocumented optional
surface. Napari officially supports PyQt6; version 6.7.1 with Qt 6.7.3 is
pinned because that pair has compatible wheels for both declared
architectures. The exact dependency closure and source hashes are stored in
the image under `/opt/spatialdata/share/doc/spatialdata/`.

## Scope

This app supports:

- the SpatialData 0.8.0 Python API, transformations, queries, aggregation,
  rasterization, concatenation, and local or user-configured remote Zarr I/O;
- `spatialdata-io` 0.7.1 readers and `spatialdata-plot` 0.4.1;
- Napari 0.8.0 with `napari-spatialdata` 0.7.2 through a local noVNC browser
  session, including multiple stores and a self-contained demo;
- command mode for Python scripts and every executable installed by the
  official dependency closure.

This app does not bundle Torch/GPU support, a Jupyter server, cloud
credentials, external datasets, or reference atlases.

## Container Contents

- `python -m spatialdata`: upstream CLI and `peek` command.
- `spatialdata-gui`: public managed GUI/noVNC helper.
- `spatialdata-gui-launcher`: internal Napari launcher used by the helper.
- Python 3.12, SpatialData 0.8.0, Napari 0.8.0,
  napari-spatialdata 0.7.2, spatialdata-io 0.7.1, spatialdata-plot 0.4.1,
  and their frozen required dependencies.
- Xvfb, twm, x11vnc, noVNC 1.7.0, Websockify 0.13.0, and Qt/X11 runtime libraries.

## Command-Line Usage

Inspect a local store:

```sh
taf-spatialdata python -m spatialdata peek sample.zarr
taf-spatialdata python -m spatialdata peek sample.zarr images labels table
```

Run an analysis script in the complete packaged Python environment:

```sh
taf-spatialdata python analysis.py
```

For example, a script can create a store:

```python
import spatialdata as sd

sdata = sd.datasets.blobs(length=128, n_points=100, n_shapes=4)
sdata.write("example.zarr")
```

Use `taf-spatialdata -- --help` for the default upstream module help. Do not
use `taf-spatialdata peek ...`: automatic command mode would search for an
executable named `peek`, so upstream subcommands need the explicit
`python -m spatialdata` prefix.

Current automatic command mode reconstructs a shell command. For paths with
spaces, preserve literal quotes as part of the argument:

```sh
taf-spatialdata python "'scripts/spatial analysis.py'"
taf-spatialdata python -m spatialdata peek "'data/sample store.zarr'"
```

## GUI Usage

The helper needs a host-to-container port mapping. This loopback-only example
maps host port 8765 to the default noVNC port 5801:

```sh
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 -- sample.zarr
```

The helper immediately prints the intended URL, an SSH tunnel pattern,
Ctrl-C instructions, and the temporary internal log directory. Wait for
`SpatialData GUI is ready`, then open the printed URL. Keep that terminal open;
Ctrl-C stops Napari, noVNC, VNC, the window manager, and Xvfb, and prints a
stopping confirmation.

Useful modes:

```sh
# Verify the GUI without preparing a store.
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 --demo

# Load a real store and display its first image layer immediately.
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 \
    --auto-add-first -- sample.zarr
```

`spatialdata-gui --help` documents geometry, display, internal HTTP/VNC ports,
printed URL host/port, title, password, and startup timeout. Input paths follow
`--`, which cleanly separates helper options from Zarr paths. Multiple stores
may be provided. A path with spaces needs the same literal-quote form:

```sh
taf-spatialdata spatialdata-gui -- "'data/sample store.zarr'"
```

The default no-password mode is intended only with a loopback host binding.
For a remote machine, keep the published port on `127.0.0.1` and use the SSH
tunnel printed by the helper. If broader exposure is unavoidable, use
`--password`; deployment-level TLS, authentication, firewalling, and user
isolation remain the operator's responsibility. The password is a VNC-layer
control, adds no TLS, and its command-line value may appear in process listings
or shell history; loopback plus SSH is the preferred contract.

Docker and Podman use the same container port contract, but each backend reads
its own runtime-argument variable:

```sh
TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 --demo
```

Apptainer normally shares the host network namespace and does not use `-p`.
Choose a free host port and make the helper bind only to loopback:

```sh
TAFFISH_CONTAINER_BACKEND=apptainer \
  taf-spatialdata spatialdata-gui --bind-address 127.0.0.1 \
    --port 8765 --host-port 8765 --demo
```

Docker is the release-test backend. Podman and Apptainer follow the documented
contracts but remain backend-specific maintainer validation boundaries.

### Source-checkout validation

The installed `taf-spatialdata` wrapper above is the supported long-running
GUI entry. Current development-mode `taf run ... spatialdata-gui` buffers the
startup card and its Ctrl-C path can stop the Lisp process while leaving the
container running; this is a TAFFISH core boundary, not a GUI-helper behavior.
Do not use `taf run` for this long-running session.

When validating this unpublished source checkout, build and run the generated
wrapper instead:

```sh
taf build
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  target/taf-spatialdata-v0.8.0-r1 \
    spatialdata-gui --host-port 8765 --demo
```

This maintenance-only source command intentionally appears in README, not in
the installed wrapper help.

## Inputs and Outputs

`peek` and the GUI accept a complete SpatialData Zarr v3 directory. The GUI
rejects missing paths and incomplete directories before starting services.
`--demo` creates synthetic data in memory and needs no formal input.

`peek` writes a structural summary to standard output and does not modify the
store. Python outputs are controlled by the script; `SpatialData.write()`
creates the selected Zarr destination. The Napari UI can save screenshots or
layer data into paths visible in the container working directory. Existing
store overwrite behavior is controlled by the upstream API, not TAFFISH.

## Resources, Networking, and Platform

Both declared architectures are native. Qt uses PyQt6 and software OpenGL so
the GUI does not require a GPU or host display. Rendering large images, remote
desktop latency, and emulation can still make interaction slow. Lazy Dask data
requires memory and temporary disk when materialized; numerical threads
default to one to avoid container oversubscription.

Local GUI use does not require runtime internet access. Remote HTTP/S3 stores
require backend network permission plus user-provided credentials or fsspec
options. No credentials or external datasets are embedded. On amd64,
`libtbb12` satisfies Numba's packaged TBB extension; the arm64 Numba wheel does
not ship that extension.

The large image is dominated by the official full Python/Qt ecosystem rather
than build residue. The final stage reuses that Python 3.12 environment for
Websockify and uses a minimal window manager, avoiding a second system Python,
NumPy, and Openbox's unrelated rendering stack. Package tests, development
headers, static archives, bytecode, resolver caches, and apt indexes are
removed in their producing layers; removing further major directories would
remove supported readers, plotting, Napari, or required numerical I/O.
The measured local images are 1,806,539,525 bytes on amd64 and 1,833,413,531
bytes on arm64; about 1.43 GB is the frozen official Python ecosystem and the
remaining large layer is the Qt/X11/noVNC runtime.

## Boundaries and Troubleshooting

- `viewer directory does not exist` means a real Zarr path was not supplied;
  use an existing complete store after `--`, or use `--demo` to test the UI.
- If the browser cannot connect, confirm the host mapping targets the same
  container `--port`, and make `--host-port` match the host side of the map.
- If startup times out, inspect the log directory printed before startup; it
  contains separate Xvfb, window-manager, VNC, noVNC, and application logs while the
  container remains alive.
- GUI readiness means the noVNC page responds and the titled Napari window is
  visible; it does not mean every production dataset has finished rendering.
- Torch/GPU acceleration, Jupyter services, object-store credentials, and
  external datasets are out of scope.
- Tiny synthetic smoke validates integration, not biological correctness or
  production-scale performance.

## Testing

Eight independent offline smoke paths cover exact package/provenance identity,
five-model Zarr round-trip, upstream `peek`, spatial query and rasterization,
a real PyQt6/Napari screenshot export, a real Zarr noVNC session, readiness-
period Ctrl-C, TERM cleanup, and invalid inputs. The GUI smoke checks that
startup information precedes readiness, ports stop listening, and signals
return 130/143 as appropriate. Runtime smoke is separate from the lightweight
Dockerfile build-time check so QEMU arm64 builds do not execute a full GUI.

Browser inspection and synthetic smoke cannot prove the correctness of user
data, optional external services, scientific interpretation, or responsiveness
at production scale.

The generated wrapper was also exercised with a real Zarr path and title that
both contain spaces, host port 8766 mapped to container port 5801, startup and
ready-state Ctrl-C (130), and attached-runtime TERM (143). Browser QA reached
the real Napari window, rendered the first image layer, toggled its visibility,
found no browser console warnings/errors, and exported a valid non-empty PNG
through Napari's File menu. This is automated visual evidence; final human
aesthetic acceptance on production data remains a maintainer boundary.

## License and Citation

TAFFISH packaging is Apache-2.0. SpatialData is BSD-3-Clause; Napari,
napari-spatialdata, spatialdata-io, spatialdata-plot, noVNC, and all transitive
packages retain their own installed metadata and license terms.

Please cite:

Marconato L, Palla G, Yamauchi KA, et al. SpatialData: an open and universal
data framework for spatial omics. *Nature Methods* 21, 58-62 (2024).
[doi:10.1038/s41592-024-02212-x](https://doi.org/10.1038/s41592-024-02212-x).

Upstream resources:

- documentation: <https://spatialdata.scverse.org/en/stable/>
- source: <https://github.com/scverse/spatialdata>
- Napari plugin: <https://github.com/scverse/napari-spatialdata>
- IO: <https://github.com/scverse/spatialdata-io>
- plotting: <https://github.com/scverse/spatialdata-plot>

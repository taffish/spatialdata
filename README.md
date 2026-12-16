# spatialdata

`spatialdata` packages the official SpatialData 0.9.0 ecosystem for TAFFISH:
the core data framework, `spatialdata-io`, `spatialdata-plot`, and the
`napari-spatialdata` graphical interface.

Package identity:

- name: `spatialdata`
- command: `taf-spatialdata`
- kind: `tool`
- version: `0.9.0-r1`
- image: `ghcr.io/taffish/spatialdata:0.9.0-r1`
- platforms: native `linux/amd64` and `linux/arm64`
- app license: Apache-2.0
- upstream: [scverse/spatialdata 0.9.0](https://github.com/scverse/spatialdata/releases/tag/0.9.0)

## What This App Packages

SpatialData represents images, labels, points, shapes and associated tables in
shared coordinate systems. This release improves Zarr v3 metadata, transforms
and table joins, preserves point column order and adds the table writer's
`convert_table_strings_to_categoricals` option. Writing Zarr v2 is deprecated.
Use a fresh v3 destination; keep original stores intact when upgrading.

## Scope

Use the upstream module to inspect a store, Python to work with data and
plots, or the managed desktop to explore local stores. The image includes
the project's IO, plotting and napari extensions. There is no separate
database requirement, Jupyter service, GPU stack or hosted data service.
The wrapper does not change the upstream algorithms or store format.

## Container Contents

- `python -m spatialdata`: core CLI, with the `peek` subcommand.
- `spatialdata view`: a different CLI from napari-spatialdata. It expects a
  native display. Use `--help`: here `-h` means **headless**, not help.
- `spatialdata-gui`: managed napari desktop with Xvfb, Openbox, x11vnc,
  noVNC 1.7.0 and Websockify 0.13.0. The internal launcher and probes are
  for this service and its tests, not extra analysis commands.
- Python 3.12, SpatialData 0.9.0, spatialdata-io 0.7.1, spatialdata-plot 0.4.1,
  napari 0.8.0, napari-spatialdata 0.7.2 and PyQt6 6.7.1 / Qt 6.7.3.
  See [constraints](docker/constraints.txt) and [build inputs](docker/Dockerfile).

## Usage

Run these from a project directory with the app installed:

```sh
taf-spatialdata python -m spatialdata peek sample.zarr
taf-spatialdata python -m spatialdata peek sample.zarr images
taf-spatialdata python -m spatialdata peek sample.zarr images labels
taf-spatialdata python -m spatialdata peek --help
taf-spatialdata spatialdata-gui --help
taf-spatialdata -- --help
taf-spatialdata --help
```

To generate an example offline, save this as `example.py` in a fresh directory:

```python
import spatialdata as sd

data = sd.datasets.blobs(length=128, n_points=100, n_shapes=4)
data.write("sample.zarr")
```

```sh
taf-spatialdata python example.py
taf-spatialdata python -m spatialdata peek sample.zarr
taf-spatialdata python -m spatialdata peek sample.zarr points shapes
```

In the first summary, check the group headings and coordinate systems.
The second command selects points and shapes. Each type is a separate
argument. If the CLI rejects a combined value, remove the quotes around
the list of types. Keep the quotes around a path with spaces.

To supply a reviewed script on standard input, run
`taf-spatialdata python - < example.py` in a fresh directory instead of
running the same writer twice. The script controls all output paths.

## Command Mode

`-- --help` forwards help to the default module. A leading command name
selects an executable, so use `python -m spatialdata peek`, not a bare
`peek` or `spatialdata peek`. For names with spaces preserve the inner
quotes through command mode. Use trusted arguments only.

```sh
taf-spatialdata python "'inspect store.py'"
taf-spatialdata python -m spatialdata peek "'sample with spaces.zarr'"
```

[The packaged interface](docs/interface.cwl) describes selected verified
forms. It is not an inventory of Python APIs, IO formats or desktop widgets.

## Backend Usage and Capability Matrix

Select one backend and one example at a time. The examples use **host port
8765**, with HTTP on container port **5801** for Docker and Podman.

| Capability | Docker | Podman | Apptainer |
| --- | --- | --- | --- |
| CLI, scripts, local plots | Project mount | Project mount | Working directory / site binds |
| Desktop | Publish HTTP on host loopback | Same, with Podman run args | Host network: bind HTTP to loopback explicitly |
| Read-only input | `-v ...:ro` | `-v ...:ro` | `--bind ...:ro` |

```sh
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 --demo

TAFFISH_CONTAINER_BACKEND=podman \
TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 --demo

TAFFISH_CONTAINER_BACKEND=apptainer \
  taf-spatialdata spatialdata-gui --bind-address 127.0.0.1 --port 8765 --demo
```

For your own data, replace `--demo` with `-- sample.zarr`. To load two stores
use `-- sample.zarr second.zarr` with a single separator. To display the first
image immediately, use `--auto-add-first -- sample.zarr` (the first store
needs an image in global coordinates). For a path with spaces:

```sh
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 \
    --auto-add-first -- "'sample with spaces.zarr'"
```

### Connecting and stopping

This is a live desktop, not an HTML report. Wait for `spatialdata-gui: ready;`,
then open <http://127.0.0.1:8765/vnc.html?autoconnect=1&resize=scale>
for these examples. On a remote server, run the wrapper there and keep this
tunnel open on your computer:

```sh
ssh -N -L 8765:127.0.0.1:8765 user@server
```

The startup card appears before readiness. The helper checks the display,
window manager, application window, VNC and web service; it monitors the
children while running. Close the application normally or press Ctrl-C in
the launching terminal. **Closing the tab or tunnel does not stop the
session.** After an interruption wait for shutdown before reusing ports.
The helper reports diagnostics on failure. Its private temporary directory
is not a persistent log or output mount.

Use only trusted, isolated machines. There is **no TLS** and **no default
authentication**. Anyone with access could operate the session or see files,
sample names and metadata. Never expose the desktop or raw VNC publicly;
even loopback can be shared by other users on the host. The optional legacy
`--password` (1–8 printable non-space ASCII characters) covers VNC only,
can appear in process arguments or history and does not secure HTTP.

- `--port` sets HTTP (5801); `--vnc-port` sets private loopback VNC (5901).
  Choose distinct free ports in 1024–65535. `--host-port` and `--url-host`
  only change the printed destination. The default bind address is
  `0.0.0.0` **inside** a container. Publish HTTP on loopback only.
- Apptainer normally uses the host network: no Docker-style `-p`. Specify
  `--bind-address 127.0.0.1`; check site policy, port availability and a
  free X display (`--display :1` by default). The same applies to any
  host-network deployment.
- The default virtual desktop is 1440×900. `--geometry` accepts 1200×768
  through 3840×2160, for example `--geometry 1600x1000`. The initial
  napari window fits inside the desktop with space for the frame.
  `resize=scale` and browser fullscreen scale the view, not the virtual
  desktop or window. Different aspect ratios may leave letterboxing.

In the SpatialData tab choose the coordinate system and double-click an
element, such as `blobs_labels` in the demo. Toggle visibility in the layer
list and switch to the View tab to inspect linked table fields. Use
**File → Save Screenshot with Viewer…** for a PNG including the controls.
Choose an absolute path under the mounted project, not the temporary home;
on Linux, `/proc/self/cwd/preview.png` targets the current working directory.

## Inputs

| Input | Meaning | Notes |
| --- | --- | --- |
| Zarr directory | Local SpatialData store, not an individual chunk | Use complete v3 directories with root `zarr.json` for the desktop, after `--`. |
| Element selectors | `images`, `labels`, `points`, `shapes`, `table` | Optional after the `peek` path. Use singular `table`. |
| Python script | Trusted code in the mounted project | Set output paths explicitly. |
| `--demo` | Generated offline data | Do not combine with store paths. |

## Output Notes

`peek` prints a structural summary on stdout. Look for the loaded group
headings above the coordinate systems. The separate list at the end
describes elements that remain in the store but were left out of the object.
For example, the 0.9.0 CLI accepts `table` and rejects `tables`, yet on the
v3 example above `table` can leave the table in that final list. Run
`taf-spatialdata python -m spatialdata peek sample.zarr` without filters
and look for the **Tables** heading. A read error may also appear on
stdout with a zero exit status. Verify the directory and metadata before
trying again. A summary alone cannot validate a store. Scripts
control their own writes. Prefer a new output path; do not edit a shared
input in place. A screenshot records the visible view, not the data store.

## Resources, Databases, and Platform

Native Linux amd64 and arm64. Local stores and `--demo` require neither a
runtime download nor a reference database. Bring your own complete input
and permissions. Network stores may need credentials, additional file system
drivers and site approval. They are outside the managed desktop contract.
Do not put credentials into the image or command line.

To share an existing store, give users read/traverse permission on a
versioned directory and mount that directory read-only. For example, if
`/srv/data/v1/sample.zarr` exists, choose one:

```sh
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_DOCKER_RUN_ARGS="-v /srv/data/v1:/shared:ro" \
  taf-spatialdata python -m spatialdata peek /shared/sample.zarr images
TAFFISH_CONTAINER_BACKEND=podman TAFFISH_PODMAN_RUN_ARGS="-v /srv/data/v1:/shared:ro" \
  taf-spatialdata python -m spatialdata peek /shared/sample.zarr images
TAFFISH_CONTAINER_BACKEND=apptainer TAFFISH_APPTAINER_RUN_ARGS="--bind /srv/data/v1:/shared:ro" \
  taf-spatialdata python -m spatialdata peek /shared/sample.zarr images
```

### Optional example data

The upstream `spatialdata.datasets.cells(path="examples/0.9.0")` call can
download [cells.zip](https://exampledata.scverse.org/spatialdata/cells.zip)
(2,829,323 bytes, SHA-256
`dc9613cb9e16fd2cd8d83f3a9586eeda4af5ba8ba366f1066efb51305820c5fb`).
This is an optional example, not bundled data or a model. The registry
credits a small region derived from the
[10x Genomics Xenium Prime Cervical Cancer FFPE dataset](https://www.10xgenomics.com/datasets/xenium-prime-ffpe-human-cervical-cancer)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain
attribution and indicate changes when sharing it.

Use a fresh writable project cache. The ZIP and extracted `cells.zarr`
live under `examples/0.9.0/spatialdata/cells/`. Missing or corrupt ZIPs
may trigger network retries. Pre-seed the verified ZIP there for offline
use. If extraction was interrupted or changed, start in a fresh directory
with the verified ZIP; the loader need not repair existing extracted files.
For site use, prepare once and share only the complete store as above;
read the mounted path directly, not via a downloader in a read-only tree.
Other examples such as `raccoon()` can fetch data too. Use `blobs()` for
a generated example.

## Boundaries

The CPU image uses software OpenGL without a host display. Budget memory
and temporary storage for lazy arrays and large renders. Most of the
footprint is the frozen Python environment (about 1.5 GiB on disk), notably
Qt, LLVM, Arrow, numerical and IO libraries. Openbox manages real window
placement and menus. Removing these components to make a CLI-only image
would drop supported features. The runtime excludes compiler stages and
package download caches. Distribution sizes depend on layer compression.

## Troubleshooting

- **Missing or empty layer:** check `peek`, the selected coordinate system
  and image name. For the managed viewer, supply a local v3 directory after
  `--`; a root marker alone cannot prove a complete store.
- **Cannot connect:** check the backend, mapping, SSH tunnel, printed URL
  and whether the terminal reached ready. Use distinct HTTP, VNC and display
  settings for concurrent sessions. Change `--startup-timeout` (1–300 s,
  default 90) for a slow start. Inspect the printed component diagnostics;
  session files can disappear with the container.
- **Rootless Podman on Linux:** if `pasta` cannot open the network namespace,
  try this per-run mapping when `slirp4netns` is installed:

  ```sh
  TAFFISH_PODMAN_RUN_ARGS="--network=slirp4netns -p 127.0.0.1:8765:5801" \
    taf-spatialdata spatialdata-gui --host-port 8765 --demo
  ```

  Use a short private runtime path when creating an isolated test store.
  Deep paths can exceed Unix socket limits before the launcher starts.
  Changing the GUI timeout will not fix this. Keep existing stores intact.
- **Read-only storage:** keep inputs read-only and provide writable work
  and temporary directories. Direct Python/Qt programs may also need a
  writable configuration and plotting cache. The desktop sets private ones.
- **Stopping:** use the attached terminal. An attached interrupt returns
  130 and termination via the runtime returns 143. Sending a signal only
  to an outer shell PID is not the supported service-manager contract.

### Running from source

Short development commands such as `taf run -b docker -- python -m spatialdata peek --help`
can be useful. In Core 0.13.0, long-lived `taf run` can buffer startup
messages and leave a live container after Ctrl-C. Use the installed
wrapper above instead. To test this checkout with its matching image or
SIF available, build the local launcher, then choose **one**:

```sh
taf build
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  target/taf-spatialdata-v0.9.0-r1 spatialdata-gui --host-port 8765 --demo
TAFFISH_CONTAINER_BACKEND=podman TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  target/taf-spatialdata-v0.9.0-r1 spatialdata-gui --host-port 8765 --demo
TAFFISH_CONTAINER_BACKEND=apptainer \
  target/taf-spatialdata-v0.9.0-r1 spatialdata-gui --bind-address 127.0.0.1 --port 8765 --demo
```

## Testing

The direct smoke suite checks executable availability, runtime identity,
upstream help, synthetic Zarr round trips, selected elements, transforms,
table operations, plotting, GUI export, desktop startup and interruption,
invalid arguments and minimum geometry. The Dockerfile uses dependency and
package identity checks only. Rendering, timing and functional assertions
run outside image construction.

Generated launchers are tested separately for wrapper metadata, compiled
commands, quoted paths, scripts, read-only input, exports and foreground
session shutdown. The supported matrix is Docker and Podman on both native
platforms and Apptainer on Linux amd64. Docker and Podman have separate
normal and read-only root tests. Browser interaction is sampled, not
equivalent to validation on every backend, display or production dataset.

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

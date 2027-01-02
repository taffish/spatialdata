# SpatialData

Inspect the contents of local SpatialData Zarr stores and view image or annotation layers in napari.

SpatialData is developed by the [SpatialData project](https://spatialdata.scverse.org/en/stable/). [TAFFISH](https://taffish.com) maintains this package and its container images.

> If you find TAFFISH useful in your research, please [cite our paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `spatialdata` · `0.9.1-r1`

📖 **Usage guide** — See how to install and use this version on [TAFFISH Hub](https://taffish.github.io/en/apps/spatialdata/0.9.1-r1/).\
📦 **Container images** — Available on [Docker Hub](https://hub.docker.com/r/taffish/spatialdata) and [GHCR](https://github.com/taffish/spatialdata/pkgs/container/spatialdata).

**[Installation](#installation) · [Data and Databases](#data-and-databases) · [Quick Start](#quick-start) · [Usage](#usage) · [Graphical Interface](#graphical-interface) · [Inputs and Outputs](#inputs-and-outputs) · [Citation](#license-and-citation)**

## What's Included

**Python 3.12.16** includes SpatialData 0.9.1. Use `python -m spatialdata` for the command line or `python` before a script with `import spatialdata`. Give `spatialdata-gui` after the launcher for the napari browser desktop.

| Purpose | Packages and versions |
| --- | --- |
| Storage and import | `spatialdata 0.9.1` · `spatialdata-io 0.7.1` · `anndata 0.13.2` · `zarr 3.3.0` · `xarray 2026.7.0` |
| Visualization | `spatialdata-plot 0.4.1` · `napari 0.8.0` · `napari-spatialdata 0.7.5` · `matplotlib 3.11.1` |
| Analysis | `scanpy 1.12.3` · `numpy 2.5.2` · `scipy 1.18.0` · `pandas 3.0.5` |

Use `python -m spatialdata_io` for import. The separate `spatialdata view` command requires a native display. The browser GUI includes a demo. Annotation Save can delete the original table or shapes. Use copies and keep original inputs read-only.

See the [version constraints for dependencies](docker/constraints.txt). The runtime includes `pip 26.2.1`. The `setuptools 84.0.0` entry is a build constraint only.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

> **Before installation:** Check the [component and data terms](#license-and-citation) for this release. The packaging license does not replace those terms.

```sh
taf update
taf install spatialdata 0.9.1-r1
```

## Data and Databases

<details>
<summary>Resources, Databases, and Platform</summary>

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

#### Optional example data

The upstream `spatialdata.datasets.cells(path="examples/0.9.1")` call can
download [cells.zip](https://exampledata.scverse.org/spatialdata/cells.zip)
(2,829,323 bytes, SHA-256
`dc9613cb9e16fd2cd8d83f3a9586eeda4af5ba8ba366f1066efb51305820c5fb`).
This is an optional example, not bundled data or a model. The registry
credits a small region derived from the
[10x Genomics Xenium Prime Cervical Cancer FFPE dataset](https://www.10xgenomics.com/datasets/xenium-prime-ffpe-human-cervical-cancer)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain
attribution and indicate changes when sharing it.

Use a fresh writable project cache. With no explicit path, the downloader
uses `pooch.os_cache("spatialdata")` inside the runtime. With the example
path above, the ZIP and extracted `cells.zarr` live under `examples/0.9.1/spatialdata/cells/`. Missing or corrupt ZIPs
may trigger network retries. Pre-seed the verified ZIP there for offline
use. If extraction was interrupted or changed, start in a fresh directory
with the verified ZIP; the loader need not repair existing extracted files.
For site use, prepare once and share only the complete store as above;
read the mounted path directly, not via a downloader in a read-only tree.
The optional `raccoon()` uses SciPy's
[face.dat](https://raw.githubusercontent.com/scipy/dataset-face/main/face.dat)
(1,581,821 bytes, SHA-256
`9d8b0b4d081313e2b485748c770472e5a95ed1738146883d84c7030493e82886`).
Pre-seed that file in `pooch.os_cache("scipy-data")` inside the runtime.
A missing or invalid file can trigger a download. Consult the
[original image and reuse terms](https://pixnio.com/fauna-animals/raccoons/raccoon-procyon-lotor)
before sharing. Neither download is necessary for the generated `blobs()`
example.

</details>

## Quick Start

Run in the project directory containing a complete local `sample.zarr` store. Give the explicit store path.

```sh
taf-spatialdata-v0.9.1-r1 python -m spatialdata peek sample.zarr
```

Check the printed path and group headings, and read both output streams for errors. A damaged store can still return exit status 0.

## Usage

Use `python -m spatialdata peek` without filters for a full overview, especially when checking tables in Zarr v3 stores.

Install this release with
`taf install spatialdata 0.9.1-r1`. Use the versioned command
`taf-spatialdata-v0.9.1-r1` to select this exact release. The examples
use `taf-spatialdata` with this release selected.

Run the commands from a project directory with the app installed.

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

#### Import ordinary images and geometry

Use an RGB PNG with rows, columns and channels in that order and a
GeoJSON polygon. Run the first command with a new destination.

```sh
taf-spatialdata python -m spatialdata_io generic -i "'plain image.png'" --data-axes yxc --name picture --coordinate-system panel -o "'new set.zarr'"
taf-spatialdata python -m spatialdata_io generic --input rectangle.geojson --output "'new set.zarr'"
```

The first command stores `picture` with axes `c,y,x` in `panel`. The second
appends `rectangle` using the file stem and default `global` system.
These systems are independent. The importer does not infer alignment.
An existing destination is **modified**. Back it up, work on a copy and
use unique names. A duplicate name can be rejected. Reopen the store to
check both elements, coordinates, values and axes. Specify the real input
order even when another permutation is accepted. Declaring the PNG above
as `xyc` can swap the spatial axes and still exit 0. Compare an asymmetric
feature and the dimensions on reopening. Omit axes for shapes.

Use `taf-spatialdata python -m spatialdata_io generic --help` for syntax.
PIMS 0.7 supports the installed NumPy 2 stack and drops its optional
libtiff backend. The generic TIFF reader first tries tifffile memory
mapping and can fall back to reading the image into memory. Budget for
a full decode. The CLI help also lists `czyx`, but the generic PNG reader
accepts only the three axes `c`, `y`, `x` in some order. Treat 3D,
vendor-specific and experimental formats as separate workflows requiring
independent validation.

### Command Mode

`-- --help` forwards help to the default module. A leading command name
selects an executable, so use `python -m spatialdata peek`, not a bare
`peek` or `spatialdata peek`. For names with spaces preserve the inner
quotes through command mode. Use trusted arguments only.

```sh
taf-spatialdata python "'inspect store.py'"
taf-spatialdata python -m spatialdata peek "'sample with spaces.zarr'"
```

[The packaged interface](docs/interface.cwl) describes selected command
forms. Use a reviewed script for additional Python APIs.

<details>
<summary>Backend Usage and Capability Matrix</summary>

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
image immediately, use `--auto-add-first -- sample.zarr`. The launcher
selects the first image in the first store's read order. If this store
has no image, the viewer opens with no layer selected. It never substitutes
an image from another store. If the first image lacks a `global` transform,
open that store without the flag and choose its coordinate system.

When elements in different stores share a name, the plugin appends
a zero-based store index such as `_0` to each name in the list.
The native plugin's `Interactive.add_element` can pick the last match
by name, even a label layer. The managed launcher's `--auto-add-first` checks the source and
loads the first store's image even if another store shares its name. A real
name such as `slide_0` can also collide with the plugin's display name
for `slide` from store zero, hiding one element in the **Elements** list
even without `--auto-add-first`. Automatic loading stops if global
display names collide. In manual or native viewing, open one store
at a time without the flag and check the source of each layer.

For a path with spaces:

```sh
TAFFISH_CONTAINER_BACKEND=docker \
TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  taf-spatialdata spatialdata-gui --host-port 8765 \
    --auto-add-first -- "'sample with spaces.zarr'"
```

#### Connecting and stopping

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
even loopback can be shared by other users on the host. Prefer a trusted
host, a loopback-only HTTP mapping and an SSH tunnel for remote use.

The legacy `--password` option accepts 1–8 printable non-space ASCII
characters for VNC. HTTP still has no authentication. TAFFISH can record
the value in its local history by default, including failed calls and both
the separate-argument and equals forms. Set `TAF_HISTORY_MODE=off` before
any such invocation. This only disables TAFFISH history. Process arguments,
terminal logs and shell history can still reveal it. Avoid supplying secrets.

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
- Collapse the left noVNC sidebar before using layer controls. On a narrow
  viewport the expanded bar may intercept clicks on the eye icon. In a
  1110×940 viewport that control worked again after collapsing the bar.
  With the default desktop, the same control remained accessible with the
  bar open at 1440×900 and 1536×768. These are tested examples, not
  minimum dimensions. Increase the browser viewport if necessary.

In the SpatialData tab choose the coordinate system and double-click an
element, such as `blobs_labels` in the demo. Wait for the layer to appear
before loading another element. The plugin can ignore a second request
during loading. Verify that the requested layer has appeared and retry
when idle if necessary. Toggle visibility in the layer
list and switch to the View tab to inspect linked table fields. With
the labels layer selected, double-click `instance_id` under Observations
or either `channel_0_sum` or `channel_1_sum` under Vars. A highlighted row
can leave the previous channel on screen. Wait for the view to update
and check that **Color by** shows the requested channel. If it still
shows the old one, double-click the requested row again. Check the
channel and layer before interpreting the colors or saving the plot.
The demo table stores the channel values in `table.X`, with
`table.obs["instance_id"]` identifying the associated labels. Use
**File → Save Screenshot…** for the canvas alone or **File → Save Screenshot
with Viewer…** to include the controls. Save to a fresh PNG path under
the mounted project. The dialog can start in a temporary home. On Linux,
`/proc/self/cwd/preview.png` targets the current working directory.

#### Protect stores when annotating

Avoid **Annotation → Save** on writable originals in napari-spatialdata
0.7.5. When a shape layer has an associated table on disk, changing only
the table name and confirming the overwrite can delete the old table.
Changing only the shape name can delete the old shape and leave table
references pointing to missing geometry. The prompt may mention only the
other object. Replacements can exist only in memory despite “Layer saved”.
Changing both names or neither can also leave edits unsaved on disk.

Cancel the dialog or decline the overwrite. Back up the **whole store**.
For viewing, mount inputs separately read-only. Test edits only on a
disposable copy. Reopen it in a new process and compare shape geometry,
table keys, edited values and links with the expected result. Recover
missing data from a complete backup in a fresh location. A screenshot
preserves only the visible view.

</details>

### TAFFISH help

```sh
taf-spatialdata-v0.9.1-r1 --help
```

See [this release on TAFFISH Hub](https://taffish.github.io/en/apps/spatialdata/0.9.1-r1/) for the original help and, where available, structured guides, parameters and command previews.

## Graphical Interface

Use `spatialdata-gui` with `--demo` or open one read-only v3 store at a time. Check the source of each layer. Avoid **Annotation Save** on originals because it can delete data.

## Inputs and Outputs

### Inputs

| Input | Meaning | Notes |
| --- | --- | --- |
| Zarr directory | Local SpatialData store, not an individual chunk | Use complete v3 directories with root `zarr.json` for the desktop, after `--`. |
| Element selectors | `images`, `labels`, `points`, `shapes`, `table` | Optional after the `peek` path. Use singular `table`. |
| Python script | Trusted code in the mounted project | Set output paths explicitly. |
| `--demo` | Generated offline data | Do not combine with store paths. |

### Output Notes

With no arguments or only `--`, the launcher runs the upstream module.
It prints usage on stderr and exits 2. Use `taf-spatialdata -- --help` to
request module help with a successful exit.

Give `peek` a nonempty directory path and verify the path in the first line.
An empty string can select the current working directory.
If you omit it, the upstream CLI looks for a path named `False` in the
current directory. It can read an unintended store and exit 0 if that
directory contains valid data. If the path does not exist, it can exit 1.

`peek` prints a structural summary on stdout. Look for the loaded group
headings above the coordinate systems. The separate list at the end
describes elements that remain in the store but were left out of the object.
For example, the 0.9.1 CLI accepts `table` and rejects `tables`, yet on the
v3 example above `table` can leave the table in that final list and exit 0.
This happens both with `table` alone and with all five selectors. Run
`taf-spatialdata python -m spatialdata peek sample.zarr` without filters
and look for the **Tables** heading.

An empty directory or damaged store (for example, a non-group root
`zarr.json` in a populated v3 directory) can produce `Error: .zarr storage not found`
on stdout with **exit code 0**. A missing path can raise `FileNotFoundError`
and exit with code 1. Check both streams, the exit status and the expected
group headings before using a summary. Verify the directory and metadata
and retry with a complete store. For automation, read the store in Python
and check the expected keys before processing.

For `taf-spatialdata spatialdata view`, pass complete store directories.
A regular file, even one named `sample.zarr`, can make the native viewer
log an error on stderr and exit 0 without opening a window. The same
input error can occur with `-h` or `--headless`, even in a list of inputs. Check stderr and verify the
expected layers in the interactive window before relying on a session.

Use `spatialdata view --help` for help. Both `-h` and `--headless` still
initialize a viewer. Without a display, Qt can report a connection failure
on stderr and abort with exit code 134. Use a configured display, run
headless checks under Xvfb or open the managed desktop. Even an argument
error can create `~/.config/matplotlib`. Use an isolated writable home
when configuration changes would matter.

Scripts control their own writes. Choose a new output path and keep shared
inputs read-only. Saving a screenshot writes a PNG of the visible view.

## Technical Details

Release: [v0.9.1-r1](https://github.com/taffish/spatialdata/tree/v0.9.1-r1) · [Package manifest](https://github.com/taffish/spatialdata/blob/1cc7e5e7ecc606b524bb23fb65f267331a2a9319/taffish.toml) · Image: `ghcr.io/taffish/spatialdata:0.9.1-r1`

<details>
<summary>Package overview</summary>

`spatialdata` packages the official SpatialData 0.9.1 ecosystem for TAFFISH:
the core data framework, `spatialdata-io`, `spatialdata-plot`, and the
`napari-spatialdata` graphical interface.

Package identity:

- name: `spatialdata`
- command: `taf-spatialdata`
- kind: `tool`
- version: `0.9.1-r1`
- image: `ghcr.io/taffish/spatialdata:0.9.1-r1`
- platforms: native `linux/amd64` and `linux/arm64`
- app license: Apache-2.0
- upstream: [scverse/spatialdata 0.9.1](https://github.com/scverse/spatialdata/releases/tag/v0.9.1)

</details>

<details>
<summary>What This App Packages</summary>

SpatialData represents images, labels, points, shapes and associated tables in
shared coordinate systems. In 0.9.1, `get_centroids(..., return_area=True)`
adds area for shapes and labels, or volume for 3D labels, in the requested
coordinate system. Points have no area. The release also changes multiscale
label transforms, aggregation and table joins with no matching rows. Label
rasterization now rejects values at or above `2**53` that could lose precision.
Check label IDs and row counts when comparing runs. Keep original stores
intact and write new output to a fresh v3 directory. Upstream has deprecated
writing Zarr v2.

</details>

<details>
<summary>Scope</summary>

Use the upstream module to inspect a store, Python to work with data and
plots, or the managed desktop to explore local stores. The image includes
the project's IO, plotting and napari extensions. There is no separate
database requirement, Jupyter service, GPU stack or hosted data service.
The wrapper does not change the upstream algorithms or store format.

</details>

<details>
<summary>Container Contents</summary>

- `python -m spatialdata`: core CLI, with the `peek` subcommand.
- `spatialdata view`: a different CLI from napari-spatialdata. It expects a
  native display. Use `--help`: here `-h` means **headless**, not help.
- `spatialdata-gui`: managed napari desktop with Xvfb, Openbox, x11vnc,
  noVNC 1.7.0 and Websockify 0.13.0. The internal launcher and probes are
  for this service and its tests, not extra analysis commands.
- Python 3.12, SpatialData 0.9.1, spatialdata-io 0.7.1, spatialdata-plot 0.4.1,
  napari 0.8.0, napari-spatialdata 0.7.5 and PyQt6 6.7.1 / Qt 6.7.3.
  See [constraints](docker/constraints.txt) and [build inputs](docker/Dockerfile).

</details>

<details>
<summary>Boundaries</summary>

The CPU image uses software OpenGL without a host display. Budget memory
and temporary storage for lazy arrays and large renders. Most of the
footprint is the frozen Python environment (about 1.5 GiB on disk), notably
Qt, LLVM, Arrow, numerical and IO libraries. Openbox manages real window
placement and menus. Removing these components to make a CLI-only image
would drop supported features. The runtime excludes compiler stages and
package download caches. Distribution sizes depend on layer compression.

</details>

<details>
<summary>Testing</summary>

The direct smoke suite checks executable availability, runtime identity,
upstream help, generic RGB PNG import, synthetic Zarr round trips,
selected elements, transforms, table operations, plotting, GUI export,
desktop startup and interruption, invalid arguments and minimum geometry.
The Dockerfile checks dependencies, versions, entry points and help for
the core module and generic import. Rendering, timing and functional
assertions run outside image construction.

Generated launchers were tested separately for wrapper metadata, compiled
commands, quoted paths, scripts, read-only input, exports and foreground
session shutdown.

- Both the direct smoke suite and the generated launcher ran with Docker
  and Podman on macOS (Apple Silicon, Linux arm64 guests) and Linux
  x86-64, and with Apptainer on Linux x86-64. For Docker and Podman,
  direct runs used the default root filesystem and then a read-only
  root filesystem with a non-root user.
- Each combination also imported an asymmetric RGB PNG and a GeoJSON
  polygon, appended to existing stores and read the results back. Checks
  included pixel values, axis order, coordinates and read-only inputs.
  Docker checks also covered JPEG, TIFF and the IO subcommand help.
  We did not run vendor-specific conversions.
- Browser checks used Chromium with Docker and Apptainer on Linux x86-64.
  They covered layer visibility, channel selection and PNG export. Docker
  checks included manual selection in single and multiple stores, including
  a name collision. Check **Color by** after changing channels as described
  above. We also reproduced the Annotation save risk on disposable copies
  with Docker on Apple Silicon.
- Development-mode `taf run` was checked only with Docker on Linux x86-64.
  Short commands succeeded. Two interrupted GUI runs exited 1 without
  showing startup messages before Ctrl-C. Neither left a running test service.
  Use the generated launcher for interactive work.

</details>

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

#### Running from source

Short development commands such as `taf run -b docker -- python -m spatialdata peek --help`
can be useful. With Core 0.13.0 and Docker on Linux x86-64, `taf run`
buffered desktop startup messages. Ctrl-C returned 1. Check that the test
container has stopped and the port is free. The 0.9.0-r1 README also warns that a container can
keep running after interruption. For interactive work use the installed
launcher. To test this checkout with its matching image or SIF available,
build the local launcher and choose the command for your backend.

```sh
taf build
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_DOCKER_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  target/taf-spatialdata-v0.9.1-r1 spatialdata-gui --host-port 8765 --demo
TAFFISH_CONTAINER_BACKEND=podman TAFFISH_PODMAN_RUN_ARGS="-p 127.0.0.1:8765:5801" \
  target/taf-spatialdata-v0.9.1-r1 spatialdata-gui --host-port 8765 --demo
TAFFISH_CONTAINER_BACKEND=apptainer \
  target/taf-spatialdata-v0.9.1-r1 spatialdata-gui --bind-address 127.0.0.1 --port 8765 --demo
```

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: BSD-3-Clause.

The [Apache-2.0 license](LICENSE) applies to the TAFFISH packaging.
SpatialData, spatialdata-io, spatialdata-plot, napari and napari-spatialdata
carry BSD-3-Clause terms. Keep copyright notices and license texts with
redistributed copies. Check the separate terms for the desktop components.

- [PIMS 0.7 source](https://files.pythonhosted.org/packages/b8/02/5bf3639f5b77e9b183011c08541c5039ba3d04f5316c70312b48a8e003a9/pims-0.7.tar.gz)
  uses BSD-3-Clause. The builder verifies the archive and builds a wheel
  with setuptools 75.8.2 and wheel 0.45.1 in a separate environment.
  See `/opt/spatialdata/share/doc/spatialdata/SOURCE` for both SHA-256
  values and `PIMS-LICENSE.txt` alongside it for the complete notice.
  Preserve the NumPy Developers' notice in `pims/process.py` under
  `/opt/spatialdata/lib/python3.12/site-packages/` as well.
- [PyQt6 6.7.1](https://pypi.org/project/PyQt6/6.7.1/#files) uses the
  public GPLv3 build. See [Riverbank's licensing information](https://riverbankcomputing.com/software/pyqt/intro).
  Its wheel records the license in `METADATA`. The image includes the GPLv3
  text in `/usr/share/common-licenses/GPL-3`.
- [PyQt6-Qt6 6.7.3](https://pypi.org/project/PyQt6-Qt6/6.7.3/) declares
  LGPLv3. Consult the installed Qt `LICENSE`, individual module terms and
  [Qt 6.7.3 sources](https://download.qt.io/archive/qt/6.7/6.7.3/single/).
  QtPy uses MIT and PyQt6-sip uses BSD-2-Clause.
- [websockify 0.13.0](https://pypi.org/project/websockify/0.13.0/#files)
  uses LGPLv3. See its `dist-info/licenses/COPYING` file.
  [noVNC 1.7.0](https://github.com/novnc/noVNC/tree/v1.7.0) includes MPL-2.0
  and separately licensed parts. See the source, `LICENSE.txt` and `AUTHORS`
  in `/opt/noVNC`. Debian notices are under `/usr/share/doc`.

#### Building and replacing components

These are source locations for the upstream versions in the Linux image.
Compare the source hashes with the supplier and keep the exact artifacts,
build recipes and changes used for the binaries you distribute.

| Component | Upstream source | SHA-256 |
| --- | --- | --- |
| PyQt6 | [PyQt6-6.7.1.tar.gz](https://files.pythonhosted.org/packages/d1/f9/b0c2ba758b14a7219e076138ea1e738c068bf388e64eee68f3df4fc96f5a/PyQt6-6.7.1.tar.gz) | `3672a82ccd3a62e99ab200a13903421e2928e399fda25ced98d140313ad59cb9` |
| Qt | [qt-everywhere-src-6.7.3.tar.xz](https://download.qt.io/archive/qt/6.7/6.7.3/single/qt-everywhere-src-6.7.3.tar.xz) | `a3f1d257cbb14c6536585ffccf7c203ce7017418e1a0c2ed7c316c20c729c801` |
| PyQt6-sip | [pyqt6_sip-13.12.0.tar.gz](https://files.pythonhosted.org/packages/d1/23/16c583dbb6b53e0494dfcf7d1a44778c82e324edda62326727b37f1a5b34/pyqt6_sip-13.12.0.tar.gz) | `a7ad45c1e3cec3a2473d37ea9870b6c3baeccc560298623c8eb59265714c06e2` |
| QtPy | [qtpy-2.4.3.tar.gz](https://files.pythonhosted.org/packages/70/01/392eba83c8e47b946b929d7c46e0f04b35e9671f8bb6fc36b6f7945b4de8/qtpy-2.4.3.tar.gz) | `db744f7832e6d3da90568ba6ccbca3ee2b3b4a890c3d6fbbc63142f6e4cdf5bb` |
| websockify | [websockify-0.13.0.tar.gz](https://files.pythonhosted.org/packages/f7/9e/fa7b6322fe22a02cf34256cbe300a9468533038b1262c7960119a787b595/websockify-0.13.0.tar.gz) | `9969731116653226c4c499a8a50712c8f3f7c105c615ead7ebc6ae781f0ba954` |
| noVNC | [v1.7.0.tar.gz](https://github.com/novnc/noVNC/archive/refs/tags/v1.7.0.tar.gz) | `b1003a11b6e6e8d8f7f5e5586daae7f8ca651d8aee0aa155ff9ac841c48f52c6` |

From the project root, `docker build -f docker/Dockerfile -t spatialdata-local .`
builds for your native architecture. The builder installs prebuilt PyQt
and Qt wheels. For a different Qt build, follow the
[Linux build instructions](https://doc.qt.io/qt-6.7/linux-building.html)
with shared libraries. Keep the matching plugins, translations and other
runtime files together. Use the resulting `qmake` with the PyQt source's
`sipbuild.api` backend and the SIP and PyQt-builder versions specified in
its `pyproject.toml` when rebuilding bindings. In a private checkout, install
your compatible replacement wheels in the builder venv (or replace the
complete `PyQt6/Qt6` shared runtime under site-packages). Update constraints
and checksums as needed. Rebuild the image or SIF and check Qt library
resolution with `ldd`, then run the viewer and export a screenshot.
For Debian packages use `dpkg-query -W` to identify exact builds and
[Debian snapshots](https://snapshot.debian.org/) for matching sources.

Before distributing an image or a modified desktop, review applicable
source delivery, attribution and user relinking requirements, including the
[Qt guidance](https://www.qt.io/licensing/open-source-lgpl-obligations).
The image does not include a complete corresponding source archive. Match
the installed builds and make the required sources and build instructions
available to recipients. For online distribution under
[GPLv3 section 6(d)](https://www.gnu.org/licenses/gpl-3.0.html#section6),
publish clear source access instructions alongside the binaries and maintain
equivalent access at no extra charge. Check each actual binary, plugin,
third-party notice and any supplier patches or packaging scripts. The
upstream references above alone do not establish correspondence for every
binary. The build assumes no commercial license.

Please cite:

Marconato L, Palla G, Yamauchi KA, et al. SpatialData: an open and universal
data framework for spatial omics. *Nature Methods* 22(1), 58–62 (2025).
[DOI 10.1038/s41592-024-02212-x](https://doi.org/10.1038/s41592-024-02212-x)
and [PMID 38509327](https://pubmed.ncbi.nlm.nih.gov/38509327/).

Upstream resources:

- documentation: <https://spatialdata.scverse.org/en/stable/>
- source: <https://github.com/scverse/spatialdata>
- Napari plugin: <https://github.com/scverse/napari-spatialdata>
- IO: <https://github.com/scverse/spatialdata-io>
- plotting: <https://github.com/scverse/spatialdata-plot>

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.

ARG SPATIALDATA_VERSION=0.9.0
ARG SPATIALDATA_WHEEL_URL=https://files.pythonhosted.org/packages/aa/9c/e3dd674b9aa6057563dc22421bba567936d5fb80bc93b1c6995a96f49f2a/spatialdata-0.9.0-py3-none-any.whl
ARG SPATIALDATA_WHEEL_SHA256=34ad035b4c5eae20aa8de69c5376aeea05672503d01c9ad6788b67556cf0ac57
ARG SPATIALDATA_CONSTRAINTS_SHA256=2ff23c2ae95be5ad837fad93076c42a3ffe74639835e17dbc00898f05ebd93ee
ARG NAPARI_VERSION=0.8.0
ARG NAPARI_WHEEL_URL=https://files.pythonhosted.org/packages/58/fd/15f846a84291dbd8d51c9c1f81bdf161e436821a8ad927988466261987f5/napari-0.8.0-py3-none-any.whl
ARG NAPARI_WHEEL_SHA256=94d2d2acdac03fe4036e96fa72f0fb96623d7199e81bf3a3f5367f13ed8e8bc6
ARG NAPARI_SPATIALDATA_VERSION=0.7.2
ARG NAPARI_SPATIALDATA_WHEEL_URL=https://files.pythonhosted.org/packages/ff/20/4540041606153fa65f19a3a50626e1b8d31a0524856045096d3dc2695ac8/napari_spatialdata-0.7.2-py3-none-any.whl
ARG NAPARI_SPATIALDATA_WHEEL_SHA256=34b6c746e08039ee2a1ead3b30e6dbfa9af16288730122caa174b303ee4a5304
ARG SPATIALDATA_IO_VERSION=0.7.1
ARG SPATIALDATA_IO_WHEEL_URL=https://files.pythonhosted.org/packages/c9/81/6a081a0db19b9bde838cbed6d46f3e3e540da6673d6c50469287a3719775/spatialdata_io-0.7.1-py3-none-any.whl
ARG SPATIALDATA_IO_WHEEL_SHA256=2627c09a9a59a62793696ee773a147e6425556190f700ff358f03227423b39f0
ARG SPATIALDATA_PLOT_VERSION=0.4.1
ARG SPATIALDATA_PLOT_WHEEL_URL=https://files.pythonhosted.org/packages/c8/0e/d73bd255a6e530c181f38c1258de4e5888d8b2b58b7d316f4fd9b38ca269/spatialdata_plot-0.4.1-py3-none-any.whl
ARG SPATIALDATA_PLOT_WHEEL_SHA256=b48d56311f8d66b48e277cf78fac61e3a88dceeb1074269ddb691011223dacb1
ARG WEBSOCKIFY_VERSION=0.13.0
ARG WEBSOCKIFY_WHEEL_URL=https://files.pythonhosted.org/packages/19/e8/6476cd85a71f7cfb04ca1e199809b75bc8580d075d4338ffcde4c761d620/websockify-0.13.0-py3-none-any.whl
ARG WEBSOCKIFY_WHEEL_SHA256=ac497a8dafc7f51d28ca989f01cdf5f8add663a497d425a56b159dcb8d6a314c
ARG NOVNC_VERSION=1.7.0
ARG NOVNC_SOURCE_SHA256=b1003a11b6e6e8d8f7f5e5586daae7f8ca651d8aee0aa155ff9ac841c48f52c6

FROM debian:12-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e AS novnc

ARG NOVNC_VERSION
ARG NOVNC_SOURCE_SHA256

RUN set -eux; \
    apt-get -o Acquire::Retries=5 update; \
    apt-get -o Acquire::Retries=5 install -y --no-install-recommends ca-certificates curl; \
    curl --http1.1 -fSL --retry 5 --retry-delay 5 --retry-all-errors \
      -o /tmp/novnc.tar.gz \
      "https://github.com/novnc/noVNC/archive/refs/tags/v${NOVNC_VERSION}.tar.gz"; \
    echo "${NOVNC_SOURCE_SHA256}  /tmp/novnc.tar.gz" | sha256sum -c -; \
    mkdir -p /opt; \
    tar -xzf /tmp/novnc.tar.gz -C /opt; \
    mv "/opt/noVNC-${NOVNC_VERSION}" /opt/noVNC; \
    rm -rf /tmp/novnc.tar.gz /var/lib/apt/lists/*

FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64 AS builder

ARG SPATIALDATA_VERSION
ARG SPATIALDATA_WHEEL_URL
ARG SPATIALDATA_WHEEL_SHA256
ARG SPATIALDATA_CONSTRAINTS_SHA256
ARG NAPARI_VERSION
ARG NAPARI_WHEEL_URL
ARG NAPARI_WHEEL_SHA256
ARG NAPARI_SPATIALDATA_VERSION
ARG NAPARI_SPATIALDATA_WHEEL_URL
ARG NAPARI_SPATIALDATA_WHEEL_SHA256
ARG SPATIALDATA_IO_VERSION
ARG SPATIALDATA_IO_WHEEL_URL
ARG SPATIALDATA_IO_WHEEL_SHA256
ARG SPATIALDATA_PLOT_VERSION
ARG SPATIALDATA_PLOT_WHEEL_URL
ARG SPATIALDATA_PLOT_WHEEL_SHA256
ARG WEBSOCKIFY_VERSION
ARG WEBSOCKIFY_WHEEL_URL
ARG WEBSOCKIFY_WHEEL_SHA256
ARG NOVNC_VERSION
ARG NOVNC_SOURCE_SHA256
ARG PIP_INDEX_URL=https://pypi.org/simple

ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=5
ENV PIP_INDEX_URL=${PIP_INDEX_URL}
ENV PYTHONNOUSERSITE=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV OPENBLAS_NUM_THREADS=1
ENV OMP_NUM_THREADS=1
ENV NUMBA_CACHE_DIR=/tmp/numba-cache
ENV XDG_CACHE_HOME=/tmp/xdg-cache
ENV PATH=/opt/spatialdata/bin:${PATH}

COPY docker/constraints.txt /tmp/spatialdata-constraints.txt

RUN set -eux; \
    test "$(sha256sum /tmp/spatialdata-constraints.txt | cut -d ' ' -f 1)" = "${SPATIALDATA_CONSTRAINTS_SHA256}"; \
    python -m venv /opt/spatialdata; \
    python -m pip install 'pip==26.2.1'; \
    python -m pip install --only-binary=:all: \
      --constraint /tmp/spatialdata-constraints.txt \
      "spatialdata @ ${SPATIALDATA_WHEEL_URL}#sha256=${SPATIALDATA_WHEEL_SHA256}" \
      "napari[pyqt6] @ ${NAPARI_WHEEL_URL}#sha256=${NAPARI_WHEEL_SHA256}" \
      "napari-spatialdata @ ${NAPARI_SPATIALDATA_WHEEL_URL}#sha256=${NAPARI_SPATIALDATA_WHEEL_SHA256}" \
      "spatialdata-io @ ${SPATIALDATA_IO_WHEEL_URL}#sha256=${SPATIALDATA_IO_WHEEL_SHA256}" \
      "spatialdata-plot @ ${SPATIALDATA_PLOT_WHEEL_URL}#sha256=${SPATIALDATA_PLOT_WHEEL_SHA256}" \
      "websockify @ ${WEBSOCKIFY_WHEEL_URL}#sha256=${WEBSOCKIFY_WHEEL_SHA256}"; \
    python -m pip check; \
    mkdir -p /opt/spatialdata/share/doc/spatialdata /opt/spatialdata/share/testdata; \
    cp /tmp/spatialdata-constraints.txt /opt/spatialdata/share/doc/spatialdata/constraints.txt; \
    python -m pip freeze --all > /opt/spatialdata/share/doc/spatialdata/requirements.freeze.txt; \
    printf '%s\n' \
      "upstream_repo=https://github.com/scverse/spatialdata" \
      "upstream_tag=${SPATIALDATA_VERSION}" \
      "upstream_version=${SPATIALDATA_VERSION}" \
      "wheel_url=${SPATIALDATA_WHEEL_URL}" \
      "wheel_sha256=${SPATIALDATA_WHEEL_SHA256}" \
      "napari_version=${NAPARI_VERSION}" \
      "napari_wheel_url=${NAPARI_WHEEL_URL}" \
      "napari_wheel_sha256=${NAPARI_WHEEL_SHA256}" \
      "napari_spatialdata_version=${NAPARI_SPATIALDATA_VERSION}" \
      "napari_spatialdata_wheel_url=${NAPARI_SPATIALDATA_WHEEL_URL}" \
      "napari_spatialdata_wheel_sha256=${NAPARI_SPATIALDATA_WHEEL_SHA256}" \
      "spatialdata_io_version=${SPATIALDATA_IO_VERSION}" \
      "spatialdata_io_wheel_url=${SPATIALDATA_IO_WHEEL_URL}" \
      "spatialdata_io_wheel_sha256=${SPATIALDATA_IO_WHEEL_SHA256}" \
      "spatialdata_plot_version=${SPATIALDATA_PLOT_VERSION}" \
      "spatialdata_plot_wheel_url=${SPATIALDATA_PLOT_WHEEL_URL}" \
      "spatialdata_plot_wheel_sha256=${SPATIALDATA_PLOT_WHEEL_SHA256}" \
      "websockify_version=${WEBSOCKIFY_VERSION}" \
      "websockify_wheel_url=${WEBSOCKIFY_WHEEL_URL}" \
      "websockify_wheel_sha256=${WEBSOCKIFY_WHEEL_SHA256}" \
      "novnc_version=${NOVNC_VERSION}" \
      "novnc_source_sha256=${NOVNC_SOURCE_SHA256}" \
      "constraints_sha256=${SPATIALDATA_CONSTRAINTS_SHA256}" \
      "python_requirement=>=3.12" \
      "scope=SpatialData core package plus its official GUI, IO, and plotting ecosystem" \
      "qt_binding=PyQt6 selected from napari's supported pyqt6 extra for dual-architecture wheels" \
      "boundary=Torch, GPU acceleration, Jupyter server, and external datasets are not installed" \
      > /opt/spatialdata/share/doc/spatialdata/SOURCE

# Keep examples, package data, licenses and importable test utilities.
RUN set -eu; \
    find /opt/spatialdata/lib/python3.12/site-packages -type f \
      \( -name '*.a' -o -name '*.so.debug' \) -delete; \
    find /opt/spatialdata -type d -name '__pycache__' -prune -exec rm -rf '{}' +; \
    find /opt/spatialdata -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete

FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64 AS runtime

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONNOUSERSITE=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV OPENBLAS_NUM_THREADS=1
ENV OMP_NUM_THREADS=1
ENV NUMBA_CACHE_DIR=/tmp/numba-cache
ENV XDG_CACHE_HOME=/tmp/xdg-cache
ENV DASK_TEMPORARY_DIRECTORY=/tmp/dask-worker-space
ENV PATH=/opt/spatialdata/bin:${PATH}
ENV SPATIALDATA_HOME=/opt/spatialdata
ENV SPATIALDATA_TESTDATA=/opt/spatialdata/share/testdata
ENV QT_API=pyqt6
ENV QT_QPA_PLATFORM=xcb
ENV QT_X11_NO_MITSHM=1
ENV LIBGL_ALWAYS_SOFTWARE=1

RUN set -eux; \
    runtime_tbb=''; \
    if [ "$(dpkg --print-architecture)" = 'amd64' ]; then \
      runtime_tbb='libtbb12'; \
    fi; \
    for attempt in 1 2 3; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            ca-certificates \
            curl \
            dbus-x11 \
            fonts-dejavu-core \
            libdbus-1-3 \
            libegl1 \
            libfontconfig1 \
            libgfortran5 \
            libgl1 \
            libglib2.0-0 \
            libgomp1 \
            libice6 \
            libsm6 \
            libstdc++6 \
            libx11-6 \
            libx11-xcb1 \
            libxcb1 \
            libxcb-cursor0 \
            libxcb-icccm4 \
            libxcb-image0 \
            libxcb-keysyms1 \
            libxcb-randr0 \
            libxcb-render-util0 \
            libxcb-shape0 \
            libxcb-xfixes0 \
            libxcb-xinerama0 \
            libxcb-xkb1 \
            libxext6 \
            libxkbcommon0 \
            libxkbcommon-x11-0 \
            libxrender1 \
            procps \
            openbox \
            x11-utils \
            x11vnc \
            xauth \
            xdotool \
            xvfb \
            $runtime_tbb; then \
        break; \
      fi; \
      if [ "$attempt" = "3" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

COPY --from=builder /opt/spatialdata /opt/spatialdata
COPY --from=novnc /opt/noVNC /opt/noVNC

ARG SPATIALDATA_VERSION
RUN python -m pip check && python -c 'import sys; from importlib.metadata import version; sys.exit(version("spatialdata") != sys.argv[1])' "$SPATIALDATA_VERSION"

COPY --chmod=0755 docker/spatialdata_smoke.py /opt/spatialdata/share/testdata/spatialdata_smoke.py
COPY --chmod=0755 docker/spatialdata-gui /opt/spatialdata/bin/spatialdata-gui
COPY --chmod=0755 docker/spatialdata_gui.py /opt/spatialdata/bin/spatialdata-gui-launcher
COPY --chmod=0755 docker/spatialdata-gui-smoke /opt/spatialdata/bin/spatialdata-gui-smoke
COPY --chmod=0644 docker/rfb-probe.py /opt/spatialdata/share/testdata/rfb-probe.py

EXPOSE 5801
WORKDIR /work
ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=spatialdata

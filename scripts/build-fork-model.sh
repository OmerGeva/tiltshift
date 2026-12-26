#!/usr/bin/env bash
# Run unreviewed recipes on a disposable Ubuntu runner. The service gets a
# fresh environment and a private copy of the public checkout. It cannot see
# the runner home (credentials, command files, caches) or write to the host.
set -euo pipefail
root=$(sudo mktemp -d /opt/model.XXXXXXXX)
trap 'sudo rm -rf -- "$root"' EXIT
sudo useradd --system --home-dir "$root" --no-create-home modelbuild
sudo mkdir "$root/source"
sudo cp -a . "$root/source/"
sudo chown -R modelbuild "$root"
# Never interpret contributor output as GitHub Actions workflow commands.
stop=$(cat /proc/sys/kernel/random/uuid)
echo "::stop-commands::$stop"
sudo systemd-run --quiet --wait --pipe --collect --uid=modelbuild \
  --working-directory="$root/source" \
  -p ProtectHome=yes -p ProtectSystem=strict -p "ReadWritePaths=$root" \
  -p PrivateTmp=yes -p PrivateDevices=yes -p NoNewPrivileges=yes \
  -p ProtectProc=invisible -p RestrictSUIDSGID=yes -p RuntimeMaxSec=900 \
  /usr/bin/env -i HOME="$root" PATH="$(dirname "$(command -v node)"):$(dirname "$(command -v python3.13)"):/usr/bin:/bin" \
    LD_LIBRARY_PATH="${LD_LIBRARY_PATH:-}" LANG=C.UTF-8 CI=true \
    GIT_AUTHOR_NAME="$GIT_AUTHOR_NAME" GIT_AUTHOR_EMAIL="$GIT_AUTHOR_EMAIL" \
    GIT_COMMITTER_NAME="$GIT_COMMITTER_NAME" GIT_COMMITTER_EMAIL="$GIT_COMMITTER_EMAIL" \
    /bin/bash -ec 'npm run setup -- --no-tiles
      npm run release -- --build "$HOME/release" --pull "$1" --head "$2"' build "$PULL" "$HEAD"
echo "::$stop::"
# Only regular output files cross back to the upload step, after the service
# and all its children have exited. The separate stage job validates contents.
sudo test -d "$root/release"
if [[ -n $(sudo find "$root/release" ! -type f ! -type d -print -quit) ]]; then
  echo "Invalid model output" >&2
  exit 1
fi
sudo cp -R "$root/release" "$RUNNER_TEMP/release"
sudo chown -R "$(id -u):$(id -g)" "$RUNNER_TEMP/release"

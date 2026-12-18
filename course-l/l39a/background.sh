#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:$PATH"
mkdir "$HOME/.cka-start"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
git clone --depth 1 --branch main https://github.com/HimanM/cka-killercoda.git "$HOME/cka-killercoda"
cd "$HOME/cka-killercoda"
python3 exam.py install
startexam L39a --yes
touch "$HOME/.cka-start/ready"
trap - EXIT

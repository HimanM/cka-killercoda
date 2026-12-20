#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:$PATH"
mkdir "$HOME/.cka-start"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
for tool in python3 git curl openssl; do
    if ! command -v "$tool" >/dev/null; then
        apt-get update -qq
        DEBIAN_FRONTEND=noninteractive apt-get install -y python3 git curl openssl
        break
    fi
done
git clone --depth 1 --branch main https://github.com/HimanM/cka-killercoda.git "$HOME/cka-killercoda"
cd "$HOME/cka-killercoda"
python3 exam.py install
for n in $(seq 1 60); do
    if kubectl --request-timeout=3s get --raw=/readyz 2>/dev/null | grep -qx ok; then break; fi
    sleep 2
done
startexam X21b --yes
# Print the first task only. Leave launcher, hint and grading commands in the text file.
test -s "$HOME/X21b.txt"
sed -e '/^Fresh playground after install:/,$d' -e '/^Fresh playground after installation:/d' -e '/^Full set instead:/d' -e '/^Read: cat /d' -e '/^Verify: verifyexam /d' "$HOME/X21b.txt" > "$HOME/.cka-start/question"
test -s "$HOME/.cka-start/question"
touch "$HOME/.cka-start/ready"
trap - EXIT

#!/bin/bash
set -eu
umask 077
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
mkdir -p "$HOME/.cka-start"
rm -f "$HOME/.cka-start/ready" "$HOME/.cka-start/failed"
exec >"$HOME/.cka-start/setup.log" 2>&1
trap 'touch "$HOME/.cka-start/failed"' EXIT
for tool in python3 git curl openssl; do
    if ! command -v "$tool" >/dev/null; then
        apt-get update -qq
        DEBIAN_FRONTEND=noninteractive apt-get install -y python3 git curl openssl
        break
    fi
done
rm -rf "$HOME/cka-killercoda"
git clone --depth 1 --branch main https://github.com/HimanM/cka-killercoda.git "$HOME/cka-killercoda"
cd "$HOME/cka-killercoda"
python3 exam.py install
ready=0
for n in $(seq 1 90); do
    if kubectl --request-timeout=3s get --raw=/readyz 2>/dev/null | grep -qx ok; then ready=1; break; fi
    sleep 2
done
test "$ready" -eq 1
startexam L41a --yes
# Print the first task only. Leave launcher, hint and grading commands in the text file.
test -s "$HOME/L41a.txt"
sed -e '/^Fresh playground after install:/,$d' -e '/^Fresh playground after installation:/d' -e '/^Full set instead:/d' -e '/^Read: cat /d' -e '/^Verify: verifyexam /d' "$HOME/L41a.txt" > "$HOME/.cka-start/question"
test -s "$HOME/.cka-start/question"
touch "$HOME/.cka-start/ready"
trap - EXIT

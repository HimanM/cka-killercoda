#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
echo 'Preparing this attempt...'
for n in $(seq 1 600); do
    if test -f "$HOME/.cka-start/ready" || test -f "$HOME/.cka-start/failed"; then break; fi
    sleep 2
done
if test -f "$HOME/.cka-start/ready"; then
    echo 'Ready. Open the first step to see the question and Check button.'
    cat "$HOME/L39b.txt"
else
    tail -15 "$HOME/.cka-start/setup.log"
fi

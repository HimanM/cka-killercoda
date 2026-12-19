#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
echo 'Preparing this attempt...'
for n in $(seq 1 600); do
    if test -f "$HOME/.cka-start/ready" || test -f "$HOME/.cka-start/failed"; then break; fi
    sleep 2
done
if test -f "$HOME/.cka-start/ready"; then
    if test -f "$HOME/fault/env"; then
        source "$HOME/fault/env"
        echo 'Use source ~/fault/env in any new terminal. Check for kind-exam.'
        kubectl config current-context
    fi
    echo 'Ready. Open the first step to see the question and Check button.'
    cat "$HOME/L24b.txt"
else
    tail -15 "$HOME/.cka-start/setup.log"
fi

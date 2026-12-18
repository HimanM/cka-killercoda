#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
echo 'Preparing the playground. Wait for the question text.'
for n in {1..180}; do
    if test -f "$HOME/.cka-start/ready" || test -f "$HOME/.cka-start/failed"; then break; fi
    sleep 2
done
if test -f "$HOME/.cka-start/ready"; then
    cat "$HOME/cka-questions.txt"
else
    echo 'Setup failed or timed out. Check the creator debug view and ~/.cka-start/setup.log'
    tail -20 "$HOME/.cka-start/setup.log"
fi

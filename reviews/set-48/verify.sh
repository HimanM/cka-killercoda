#!/bin/bash
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
test -f "$HOME/.cka-start/ready" || exit 1
exec verifyexam X10b

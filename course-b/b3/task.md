## B3 · DNS fails while the servers are healthy

The isolated cluster passed its first DNS test. The probe now times out resolving kubernetes.default. Preserve the existing DNS Service address and both DNS transports. Restore discovery without replacing CoreDNS.

Use only this nested cluster. In every terminal run `source ~/fault/env` and confirm `kubectl config current-context` returns `kind-exam` before working.

Select **Check** after solving. For details run `verifyexam B3`. Read the prompt again with `cat ~/B3.txt`. Verify runtime behavior separately.

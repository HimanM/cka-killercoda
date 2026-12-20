## L33b · The listener and its backend disagree

### Network 17   /   The same route now attaches, but ResolvedRefs is false with RefNotPermitted. It targets a Service in data.

Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

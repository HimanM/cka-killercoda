Both namespaces `ops-blue` and `ops-green` run a Pod named `checkout` with containers `app` and `audit`:
- Locate the `ERROR` log line for `id=42` from the failed previous container instance.
- Save only that original log line in `~/trace.log`.
- Save `<namespace> <pod> <container>` as a single space-separated line in `~/source.txt`.

Preserve both `checkout` Pods without recreating them.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

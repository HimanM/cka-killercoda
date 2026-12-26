Pod `invoice` in one of namespaces `ops-blue` or `ops-green` cannot start:
- Record `<namespace> <pod> <reason>` for its `Warning` event as a single space-separated line in `~/mount.txt`.
- Restore the missing configuration source so the affected Pod reads `prod` from `/etc/billing/mode`.

Keep both Pod UIDs and the healthy namespace unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

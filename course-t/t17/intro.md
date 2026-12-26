Update only the API server endpoint in `~/lab.conf` to match `/etc/kubernetes/admin.conf`. Preserve the existing context, CA data, and user credentials in `~/lab.conf`.

Inspect `~/lab.conf` and `/etc/kubernetes/admin.conf` before editing, and verify API readiness with `~/lab.conf`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

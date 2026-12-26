A dedicated `etcd` member on `127.0.0.1` port `16379` has an active quota alarm. Only key `scratch` is disposable. Keep key `marker`, recover write capability, and write `write-test=ok` without touching the Kubernetes datastore.

Target only the dedicated `etcd` member on `127.0.0.1` port `16379`.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

A separate `3`-member `etcd` training store listens on `127.0.0.1` at ports `16379`, `16389`, and `16399`, and member `lab2` is down. Prove quorum by writing `evidence=committed` and save a snapshot to `/root/cka-recovery/quorum.db` while preserving all members.

Target only the training `etcd` endpoints on ports `16379`, `16389`, and `16399`; do not modify the cluster `etcd` store.

---

**Two-node cluster.** Use the controlplane terminal. Setup stages the exercise on this disposable cluster. Wait for Ready before diagnosing it.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

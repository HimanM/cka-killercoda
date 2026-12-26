On `controlplane`, the local `etcd` process fails after a configuration edit. Diagnose the failure and restore full API readiness while preserving existing `etcd` data, PKI, and ConfigMap `original` in namespace `cka-proof` (a known-good copy is in `/root/cka-recovery`).

Inspect the running containers and static manifests on `controlplane` before making changes.

---

**Disposable two-node cluster.** Setup interrupts a control-plane dependency. The API outage is intentional. Stay in this terminal. Ready means the incident has been confirmed.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

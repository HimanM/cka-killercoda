On `controlplane`, the local `etcd` Pod is no longer running and API readiness fails. Diagnose the outage and restore full API readiness while preserving existing `etcd` data, PKI, and ConfigMap `original` in namespace `cka-proof` (inspect `/root/cka-recovery` for displaced files).

During a prolonged storage outage, the API server may stop answering. Inspect the static manifests and containers on `controlplane` before making changes.

---

**Disposable two-node cluster.** Setup interrupts a control-plane dependency. The API outage is intentional. Stay in this terminal. Ready means the incident has been confirmed.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

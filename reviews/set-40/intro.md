**T8 · Isolate a NotReady worker**

**Written checkpoint.** No cluster resources are provisioned.

Worker `node01` stopped reporting after a reboot while other nodes remain `Ready`.
- Determine whether the fault is a stopped `kubelet`, an inactive container runtime, or node networking, and recover `node01` without resetting it.

### Question

Namespace of the node heartbeat and advancing field within Lease spec

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/T8.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

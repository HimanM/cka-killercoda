## D12 · LimitRange, quota and failed admission

### A namespace must default new containers to a 100m CPU request and 256Mi memory limit. Cap total CPU requests at two cores and total Pods at 12. Explain why a Deployment can be created while its Pods are rejected.

Create container-defaults and team-cap in dev.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

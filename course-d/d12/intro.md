Configure admission controls in namespace `dev`:
- Create LimitRange `container-defaults` setting default container requests to `100m` CPU and `64Mi` memory, and default container limits to `500m` CPU and `256Mi` memory.
- Create ResourceQuota `team-cap` capping total CPU requests at `2` and total Pods at `12`.

Create `container-defaults` and `team-cap` in namespace `dev`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

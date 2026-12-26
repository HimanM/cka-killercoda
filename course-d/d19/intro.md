In namespace `placement`, scale Deployment `reader` to `4` replicas using a hard `topologySpreadConstraints` rule (`whenUnsatisfiable` `DoNotSchedule`, `topologyKey` `kubernetes.io/hostname`, `maxSkew` `1`, `matchLabels` `app=reader`).
- Preserve the prepared toleration and both node taints, and verify a `2` + `2` distribution across both hosts.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

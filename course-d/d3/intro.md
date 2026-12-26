Create Pod `encoder` in namespace `shop` using required node affinity so it runs on a node with label `disk` equal to `ssd` or `nvme` and `lab.example/units` greater than `7` (at least `8`), or on any node with `pool=overflow`.

Create Pod `encoder` in namespace `shop` with two `nodeSelectorTerms` under `requiredDuringSchedulingIgnoredDuringExecution`; `Pending` is acceptable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

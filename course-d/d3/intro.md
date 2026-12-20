## D3 · Required node affinity and OR logic

### Run shop/encoder on a node that has disk label ssd or nvme and at least eight accelerator units, or on any node in pool=overflow. A key named lab.example/units contains the integer count as a string.

Create encoder using two required node affinity terms in shop. Pending is acceptable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Written checkpoint.** No cluster resources are provisioned.

Three identical Pods must share one node with `4000m` allocatable CPU and `8192Mi` allocatable memory:
- Leave `10%` of allocatable CPU and memory free.
- Other workloads on the node already request `600m` CPU and `1024Mi` memory.
- Each new Pod includes a sidecar container requesting `50m` CPU and `64Mi` memory.
Calculate the maximum whole-unit CPU and memory request per main container.

### Question

Allocatable is 4000m and 8192Mi. Give the CPU and memory per main container including units

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/W4.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

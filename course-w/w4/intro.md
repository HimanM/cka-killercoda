## W4 · Size three replicas on one node

**Written checkpoint.** No resources are provisioned.

### Three identical Pods must share one node. Leave 10% of allocatable CPU and memory free. Other workloads request 600m and 1024Mi. Each new Pod includes a sidecar requesting 50m and 64Mi. Calculate the maximum whole-unit request per main container.

### Question

Allocatable is 4000m and 8192Mi. Give the CPU and memory per main container including units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W4.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

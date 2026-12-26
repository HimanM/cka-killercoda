**Written checkpoint.** No cluster resources are provisioned.

A team requires four placement behaviors: run only on SSD nodes, co-locate with cache Pods, spread frontend Pods across separate hosts, and distribute replicas evenly across zones. Identify the Pod `spec` field evaluated in each case.

### Question

One Pod spec key for exact node labels, two affinity subkeys, then the spread key

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D1.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

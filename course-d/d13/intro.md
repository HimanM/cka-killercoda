## D13 · Why replica three stays Pending

**Written checkpoint.** No resources are provisioned.

### Three lab nodes have distinct hostnames. Nodes one and two have disk=ssd. Node three is still labelled disk=hdd after a confirmed SSD upgrade. Three Pods use the rules below. Correct only a stale node label and preserve hard separation.

### Question

Which node and label assignment correct the stale hardware inventory?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D13.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

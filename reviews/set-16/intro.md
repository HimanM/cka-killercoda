**J28 · A small response works, a large one stalls**

**Written checkpoint.** No cluster resources are provisioned.

A `Flannel` `VXLAN` cluster has a `1500`-byte IPv4 underlay. A small HTTP health check to a remote Pod succeeds, while a large response from the same server stalls; both work locally.
- Determine the expected inner MTU and ICMP probe payload size before blaming DNS or modifying the application.

### Question

Assuming 50 bytes VXLAN overhead, give the inner MTU then IPv4 ICMP payload size for a full-size probe

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/J28.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

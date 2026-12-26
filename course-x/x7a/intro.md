**Written checkpoint.** No cluster resources are provisioned.

A Debian worker node has Docker Engine and a supplied `cri-dockerd` package. Docker works, but the CRI probe fails. Enable the intended adapter and prove that `kubelet` can use its socket.

### Question

Give the cri-dockerd socket unit name and the crictl command word to check runtime status

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/X7a.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

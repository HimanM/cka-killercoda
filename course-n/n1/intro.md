**Written checkpoint.** No cluster resources are provisioned.

In namespace `shop`, Pod `client` can reach a local backend Pod on its own node, but times out reaching a replica of the same application on a remote worker node. Identify the first diagnostic target to test directly from Pod `client` to bypass DNS and Service translation.

### Question

After testing a local Pod, which numeric address avoids DNS and Service translation on the remote worker? Use PodIP or ClusterIP

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N1.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

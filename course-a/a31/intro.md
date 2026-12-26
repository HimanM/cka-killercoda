Using the signed `reporter` client credentials and API endpoint under `/root/access`, configure a self-contained default kubeconfig for Linux user `learner` with context `reports` and default namespace `reports`. Verify that `learner` can list Pods in `reports` and cannot list Secrets, while leaving `root`'s kubeconfig intact.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

**Namespace:** `release-lab`

Create Kustomize overlay `drill/audit` using `../base`. Set namespace `audit`, name prefix `audit-`, and `3` replicas, and render to `/tmp/audit.yaml`. Keep image `nginx:1.29`, and do not create namespace `audit` or modify the live release.

Work from `~/cka-mock/release` using the starter chart there. Use a fresh playground for a new attempt.

Work in directory `~/cka-mock/release`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

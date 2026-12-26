**P20 · The failed release contains the right image**

**Written checkpoint.** No cluster resources are provisioned.

Helm release `pilot` is installed in namespace `flight` using `~/cka-mock/release/agent` (`2` replicas, `nginx:1.28`, selector `app=pilot`). Chart `~/cka-mock/release/bad` changes both the selector and Pod template label to `app=changed`, causing an upgrade to `1.29` to fail. Identify the immutable Deployment field that blocks the upgrade.

### Question

Which Deployment field cannot be changed by the broken upgrade? Give its path beginning with spec

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/P20.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

Update `~/rejected.yaml` so Pod `safe` in namespace `shop` complies with `restricted` Pod Security Admission using non-root UID `1000`, then create Pod `safe` and verify it becomes `Ready`.

Preserve the `pod-security.kubernetes.io/enforce=restricted` policy on namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

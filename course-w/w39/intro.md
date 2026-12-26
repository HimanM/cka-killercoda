In namespace `limits-lab`, configure namespace defaults and immutable configuration:

- Create LimitRange `container-limits` for type `Container` with `defaultRequest` of `100m` CPU and `128Mi` memory, `default` limits of `250m` CPU and `256Mi` memory, and `max` limits of `500m` CPU and `512Mi` memory.
- Create immutable ConfigMap `app-config-v1` with `immutable` set to `true` and key `MODE` set to `prod`.
- Create Pod `worker` using image `busybox:1.36` running `sleep 3600` without an explicit `resources` block, mounting `app-config-v1` at `/etc/config`.
- Verify that Pod `worker` is `Ready`, receives the defaulted requests and limits, and reads `prod` from `/etc/config/MODE`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

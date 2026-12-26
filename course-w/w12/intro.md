Create `Job` `audit-run` in namespace `shop` using image `busybox:1.36` for both containers and `restartPolicy` `Never`:
- Native sidecar (`initContainers` with `restartPolicy: Always`) named `reader`: mount `emptyDir` volume `reports` at `/out`, start first, and stream `/out/log` without blocking `Job` completion.
- Main container `task`: mount `emptyDir` volume `reports` at `/out`, write `complete` to `/out/log`, and exit `0`.

Confirm `Job` `audit-run` in namespace `shop` reaches `Complete` and container `reader` logs `complete`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

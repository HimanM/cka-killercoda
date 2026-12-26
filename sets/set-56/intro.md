**W7 · Share a log between two containers**

Create Pod `logger` in namespace `shop` with two regular containers using image `busybox:1.36`:
- Container `writer`: mount `emptyDir` volume `logs` at `/var/log`, append a line containing `tick` to `/var/log/app.log` on each start, and exit so it restarts (for example, after sleeping `60` seconds).
- Container `reader`: mount the same `emptyDir` volume `logs` at `/logs` and stream `/logs/app.log` to standard output.

Confirm that previous `tick` lines in `/logs/app.log` survive a restart of container `writer` within Pod `logger`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

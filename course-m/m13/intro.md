Create Pod `logger` in namespace `shop` with two regular containers, `writer` and `reader`, both using image `busybox:1.36`. On each start, `writer` must append a line containing `tick` to `/var/log/app.log` and `reader` must stream the file to standard output.

Mount one `emptyDir` volume named `logs` at `/var/log` in container `writer` and `/logs` in container `reader`. Confirm previous lines survive a `writer` restart within this Pod.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

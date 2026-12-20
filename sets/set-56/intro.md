**W7 · Share a log between two containers**

#### Create Pod shop/logger with two regular containers, writer and reader, both using busybox:1.36. On each start, writer must append a line containing tick to /var/log/app.log. Stream the file to reader’s standard output.

Mount one emptyDir named logs at /var/log in writer and /logs in reader. Confirm previous lines survive a writer restart within this Pod.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

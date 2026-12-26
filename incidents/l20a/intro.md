In namespace `shop`, Deployment `logs` runs containers `writer` and `reader`, but `reader` prints nothing because each container mounts a separate `emptyDir` volume at `/log`. Update Deployment `logs` so both containers share the writer's `/log` volume while retaining their commands, and prove `reader` prints `invoice`.

Keep both container commands unchanged on Deployment `logs` in namespace `shop`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

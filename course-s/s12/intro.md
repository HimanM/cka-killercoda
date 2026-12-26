Unused PersistentVolumeClaim `archive` in namespace `vault` is `Pending`.
- Record only the binding event reason in `~/binding.txt`.
- Replace only this empty, never-bound claim `archive` in namespace `vault` with a `1Gi` classless `ReadWriteOnce` claim that preserves the existing selector and binds to the original `1Gi` PersistentVolume `cka-archive`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

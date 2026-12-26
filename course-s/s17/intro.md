Restore Pod `reader` in namespace `vault` using existing PersistentVolume `cka-vault`.
- Replace only the empty, never-bound claim `backup` in namespace `vault` with a classless `1Gi` `ReadWriteOnce` claim for `cka-vault`.
- Recreate Pod `reader` in namespace `vault` with container `app` (`busybox:1.36`) mounting volume `files` at `/data` from claim `backup`, preserving the original record.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

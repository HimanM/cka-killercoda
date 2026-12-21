#### Increase vault/data from 32Mi to 64Mi. Keep the original PVC, PV and running reader Pod. Save the original /data/record from the mounted volume to ~/record.txt after expansion. Wait for both objects to report the new capacity.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

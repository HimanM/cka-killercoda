#### Create StorageClass cka-manual with no provisioner, Immediate binding, Retain and expansion allowed. Create 1Gi RWO Retain PV cka-disk using hostPath /var/local/cka-disk with DirectoryOrCreate. Bind vault/disk for 512Mi. Run vault/reader with app using busybox:1.36 and files at /data on the hostname in ~/worker.txt. Copy ~/value.txt to /data/record.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

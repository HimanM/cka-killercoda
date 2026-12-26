Configure dynamic local storage defaults for the cluster.

- Create StorageClass `local-wait` using provisioner `rancher.io/local-path` and volumeBindingMode `WaitForFirstConsumer`.
- Configure `local-wait` as the only default StorageClass in the cluster by removing the default annotation from any previously default StorageClass.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

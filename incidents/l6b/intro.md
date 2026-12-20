## L6b · Two ways to lose policy connectivity

### Repair 32   /   The Tigera operator is Ready. New Pods still fail to obtain addresses on w2.

Adapted lab. Offline Calico configuration case. Inspect ~/events.txt then fix node selection in ~/calico-node.yaml so the DaemonSet covers the listed worker. Validate locally. Do not install Calico.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

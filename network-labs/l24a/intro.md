## L24a · No network after bootstrap

### Network 01   /   All nodes are NotReady after init. The runtime reports NetworkPluginNotReady. Decide whether to install a plugin.

Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

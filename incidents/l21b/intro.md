## L21b · Keep the correct disk and class

### Repair 38   /   Two classes are marked default. Future claims must use fast. A bound claim must keep its existing storage.

Set fast as the only default StorageClass. Preserve slow and the original bound drill/history claim and volume. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

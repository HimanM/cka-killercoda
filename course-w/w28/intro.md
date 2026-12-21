#### Fix ~/queue.yaml and deploy it in dispatch. Keep the name, labels and web container. Use nginx:1.27 with CPU and memory requests of 50m and 64Mi. Keep limits at 100m and 128Mi. Create the target namespace if absent. Leave the corrected file in place.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

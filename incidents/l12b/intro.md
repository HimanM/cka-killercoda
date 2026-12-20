## L12b · Unknown targets and an idle queue

### Repair 39   /   A queue worker must wake from zero. A CPU-only HPA with minimum zero fails validation.

Adapted lab. Correct ~/queue.yaml to pass server dry-run using an External metric called queue_depth. Use minimum 1 on hosts without HPAScaleToZero. No external adapter is installed.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

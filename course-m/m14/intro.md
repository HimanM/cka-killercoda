**Written checkpoint.** No cluster resources are provisioned.

Make StorageClass `fast` the only default StorageClass while both `fast` and `slow` exist. Grow PersistentVolumeClaim `orders` in namespace `shop` from `5Gi` to `8Gi`, preserving the original claim, data, and PersistentVolume.

Evidence exercise only; write your answer on this playground without changing host or storage state.
Initially `slow` is the sole default, `fast` allows volume expansion, and PersistentVolumeClaim `orders` in namespace `shop` uses `fast` with a `5Gi` filesystem mounted at `/data` on Pod `orders-0`. Never change default classes on a shared cluster for this exercise.

### Question

Give the new sole default class, target claim size and in-Pod command to check mounted capacity

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/m14.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

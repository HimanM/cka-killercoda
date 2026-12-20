## W1 · Roll forward and roll back

### Update the nginx container of shop/web to nginx:1.28. Keep at least two ready replicas during the rollout. If the release fails, restore revision 2. Assume two healthy replicas, a working readiness probe and room for one extra Pod.

Perform the successful upgrade with zero unavailable and one surge on web. Rehearse the rollback decision separately.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

In namespace `studio`, configure Service exposure and compare DNS resolution from two controllers:
- Expose Pod `web` in namespace `studio` as `ClusterIP` Service `web` on port `80` with `targetPort` `8080`.
- Create standalone `ReplicaSet` `lookup` in namespace `studio` with `2` replicas, label `app=lookup`, and container `tools` using image `busybox:1.36` sleeping `3600` seconds.
- Create `Deployment` `dns` in namespace `studio` with `2` replicas, label `app=dns`, and container `tools` using image `busybox:1.36` sleeping `3600` seconds.
- From a Pod in `ReplicaSet` `lookup`, run a DNS lookup for `web.studio.svc.cluster.local` and save the output to `~/lookup.txt`.
- From a Pod in `Deployment` `dns`, run a DNS lookup for `kubernetes.default.svc.cluster.local` and save the output to `~/dns.txt`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

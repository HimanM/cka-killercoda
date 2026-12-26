NetworkPolicy `allow` in namespace `shop` currently admits all Pods in `team-a` as well as `role=front` Pods in other namespaces. Edit NetworkPolicy `allow` in namespace `shop` to permit only Pods with label `role=front` in namespace `team-a` to reach Service `api` on TCP port `8080`.

Preserve the original NetworkPolicy `allow` UID and test from Pod `good` and Pod `bad` in `team-a` and Pod `good` in `team-b`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

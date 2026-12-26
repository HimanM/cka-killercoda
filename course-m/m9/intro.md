Service `api` in namespace `shop` selects `app=apis` and targets port `8081`, while actual Pods use `app=api` and listen on port `8080`. Preserve port `80` and the `clusterIP`, and prove `/health` works from Pod `client` in namespace `shop`.

Use the existing Service `api` in namespace `shop` after recording its `clusterIP` and UID. Wait for Pods `api` and `client`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

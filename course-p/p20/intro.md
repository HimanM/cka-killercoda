Helm release `pilot` is already installed in namespace `flight` from `~/cka-mock/release/agent` (`2` replicas, `nginx:1.28`, selector `app=pilot`). Chart `~/cka-mock/release/bad` changes both the selector and Pod template label to `app=changed`.
- Trigger the failed upgrade of `pilot` in namespace `flight` to image tag `1.29` using `~/cka-mock/release/bad`.
- Keep the live Deployment on `nginx:1.28` with `2` replicas and its original UID and selector, and leave the failed revision in Helm history for inspection.

Work from `~/cka-mock/release` using charts `./agent` and `./bad` in namespace `flight`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

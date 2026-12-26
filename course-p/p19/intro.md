Deployment `west-web` and Service `west-web` from the `blue` release are already installed in namespace `dev`. Overlay `~/cka-mock/05/west` now sets `COLOR=green` and introduces an invalid selector change.
- Repair `~/cka-mock/05/west` and apply it so `COLOR=green` is active without replacing Deployment `west-web` or changing the Service selector.
- Preserve the existing Deployment UID, selector `app=web`, and Pod template label `team=orders`.

Work from `~/cka-mock/05` and apply the repaired `west` overlay to namespace `dev`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

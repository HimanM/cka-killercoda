Using the Kustomize base under `~/cka-mock/05/base`, build overlay `vault` at `~/cka-mock/05/vault` without modifying `base`:
- Set namespace `dev` and `namePrefix` `demo-`.
- Configure `secretGenerator` for Secret `login` with key `password` (`lab-only`, no trailing newline), retaining the generated hash suffix.
- Set environment variable `DB_PASSWORD` on container `nginx` from key `password` of Secret `login`.

Work from `~/cka-mock/05`; evaluation renders overlay `vault` without applying it.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

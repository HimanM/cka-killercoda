Three candidate NetworkPolicy manifests are located in `~/netpol-options/` (`policy-a.yaml`, `policy-b.yaml`, and `policy-c.yaml`).

- Inspect all three files without modifying them.
- Apply only the least-permissive NetworkPolicy so that Pods in namespace `frontend` with label `app=web` can reach Service `api` in namespace `backend` on TCP port `8080`, while other Pods such as `other` in `frontend` and `rogue` in `external` are blocked.
- Do not create any other NetworkPolicy in namespace `backend`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

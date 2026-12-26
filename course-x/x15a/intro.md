In namespace `tools`, only Pods with label `role=reader` may initiate connections to Pods with label `app=db` in namespace `data` on TCP port `5432`. Their DNS is already allowed by a separate rule. Add only the outbound database rule.

Create NetworkPolicy `db-out` in namespace `tools`. Do not add a DNS rule to this object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

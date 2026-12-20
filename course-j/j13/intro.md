## J13 · Prove whether policy is enforced

### In a disposable lab, distinguish broken HTTP from missing ingress enforcement. Use two ordinary Pods as clients. Keep DNS and the Service proxy out of the test.

Namespace policytrial. Server and both clients are ready to inspect. Add only-good for app=server allowing only role=good in this namespace over TCP 80.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

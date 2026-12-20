## q13 · Service traffic

**Namespace** `pathlab`

### Create echo-in, ingress only. Select app=echo, allow only role=probe from the same namespace on TCP port 80. Use matchLabels. Preserve isolate.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

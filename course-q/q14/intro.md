## q14 · Service traffic

**Namespace** `pathlab`

### Create Egress-only policy probe-out for role=probe. Use one rule allowing app=echo in the same namespace on TCP 80. Keep isolate. DNS is a separate rule in q15.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## q15 · Service traffic

**Namespace** `pathlab`

### In probe-out allow role=probe to reach only Pods labeled k8s-app=kube-dns in kube-system on UDP and TCP 53. Use matchLabels and one combined peer. Keep the app=echo TCP 80 rule. Verify probe and outsider.

Keep both clients and isolate. The DNS exercise assumes the standard kube-dns labels and a policy-capable cluster.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

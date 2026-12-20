## q9 · Application repair

**Namespace** `repair`

### Create NetworkPolicy web-in for app=web. Permit ingress only from role=client Pods in this namespace on TCP 80. Use matchLabels. Leave egress untouched. Test good and bad clients.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

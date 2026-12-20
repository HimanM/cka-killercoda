**N5 · Write a narrow ingress policy**

#### Allow only Pods labelled role=client in namespace tools to reach shop Pods labelled app=api on TCP 8080. Leave other destination Pods unchanged. Assume no competing allows and unrestricted client egress.

Use NetworkPolicy allow-client. Test tools/good, tools/wrong and shop/local.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

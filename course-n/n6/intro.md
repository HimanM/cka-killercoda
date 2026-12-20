## N6 · Allow DNS and one egress path

### Isolate role=client Pods in tools for egress. Allow direct CoreDNS access and connections to app=api Pods in shop on TCP 8080. Assume a standard CoreDNS label and no other egress allows.

Create client-egress. The server and clients are supplied.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

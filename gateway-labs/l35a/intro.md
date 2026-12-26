Create Gateway `edge` in namespace `cka-gw` using GatewayClass `cka-eg` with exactly one listener named `http` (`HTTP`, port `80`, hostname `app.example.com`), and verify it becomes `Programmed`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port, and allow time for proxy reconciliation.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

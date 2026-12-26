In namespace `cka-gw`, HTTPRoute `shop` on Gateway `edge` is healthy, yet requests without a matching `Host` header return `404`. Send a request through the Envoy proxy with `Host` header `app.example.com` and save the successful body from `/` to `~/response`.

Envoy Gateway is installed. Check `~/gateway.txt` for exact names, host, and port; the local proxy Service may remain `Pending` externally.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

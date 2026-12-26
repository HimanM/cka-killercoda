In namespace `shop`, `1` of `3` Pods backing Service `api` listens on port `8081` during a rolling upgrade while the other `2` listen on port `8080`. All `3` Pods declare container port name `http`. Prevent intermittent failures without splitting the Service.

In namespace `shop`, repair Service `api` in place and check each numeric EndpointSlice port against the named container port.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

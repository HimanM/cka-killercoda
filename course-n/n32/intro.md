In namespace `edge-web`, Deployment `echo` runs two replicas without a declared container port.

- Update Deployment `echo` so its container declares port `8080` with name `http` and protocol `TCP`.
- Create Service `echo-svc` of type `NodePort` in namespace `edge-web` exposing port `80`, targeting named port `http`, with nodePort `30088`.
- Create Ingress `echo-ingress` in namespace `edge-web` routing host `echo.lab` and path `/echo` (`Prefix`) to Service `echo-svc` on port `80`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

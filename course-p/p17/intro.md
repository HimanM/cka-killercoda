## P17 · Build a namespace-specific overlay

### Use F2’s web Deployment and the base/kustomization.yaml from P4. Create west-web and a matching Service in dev. Add team=orders to the template, set HOST to the final Service name and read a generated ConfigMap. Keep base unchanged.

Work from ~/cka-mock/05. Build west with COLOR=blue, envFrom and a replacement from the Service name to HOST. Check the complete render. The full overlay is in the solution.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

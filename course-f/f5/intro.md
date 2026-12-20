## F5 · Generate the first draft in seconds

### In shop, prepare a two-replica Deployment called api, expose it at port 80 and prepare a CPU autoscaler. Keep every manifest for review. Do not create the Service or autoscaler yet.

From your home directory save api.yaml, svc.yaml and cpu.yaml. Name the Service front-api. Target api at CPU 65%, range 2 to 8.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

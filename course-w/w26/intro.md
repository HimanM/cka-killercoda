## W26 · Give a slow application time to start

### The studio/edge process needs 12 seconds to initialize. Allow roughly 40 seconds for startup using /health on port 8080, a 4 second interval and 1 second timeout. Preserve the fast steady-state checks and the container command.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

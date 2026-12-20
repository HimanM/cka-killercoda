## L13b · Missing agents and stalled initialization

### Repair 20   /   Pod init-shop shows Init:0/1 and no application logs. Its initializer waits for db on the wrong port.

Fix the init container of Deployment shop/init-shop to use the actual db Service port. The main container must start.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

## P19 · A harmless label breaks an upgrade

### Install the P18 overlay on a disposable cluster. Change COLOR to green. A second edit sets includeSelectors to true and the Deployment update fails. Keep the original Deployment UID and preserve team=orders on its Pods.

Use ~/cka-mock/05. The blue version is already installed. The west overlay now contains green and an invalid selector change. Repair the overlay and apply it. Keep the existing Deployment and original Service selector.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

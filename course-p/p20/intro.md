## P20 · The failed release contains the right image

### In ~/cka-mock/release, agent is the working chart. The bad copy changes both the selector and the template label to app=changed.

The working release is already installed in flight. Use ~/cka-mock/release. Trigger the failed upgrade to 1.29 using bad. Keep the live Deployment on 1.28. Leave the failed revision for inspection.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

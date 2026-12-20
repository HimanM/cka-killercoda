## B8 · Replace a broken Helm release

### The disposable release courier in courier-lab was installed from the wrong chart. Uninstall it, then install the supplied agent chart under the same release name. Use lab.yaml and override image.tag to the string 1.29. Keep the namespace and verify that two replicas are available.

Use ~/cka-mock/release. Inspect the installed release before replacing it.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

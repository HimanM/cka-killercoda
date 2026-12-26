Render the Helm chart `~/cka-mock/release/agent` using values file `~/cka-mock/release/lab.yaml` for release `metrics` in namespace `ops`. Override replicas to `3` and set image tag `1.29`. Save the rendered manifest to `/tmp/metrics.yaml` and do not install a release.

Work with `~/cka-mock/release` and save the rendered manifest to `/tmp/metrics.yaml`. Verify namespace `ops`, `3` replicas, and image `nginx:1.29`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

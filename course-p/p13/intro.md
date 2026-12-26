Create a local Helm chart named `agent` under `~/cka-mock/release/agent` along with a values override file `~/cka-mock/release/lab.yaml`:
- Configure `agent` as version `0.1.0` (`appVersion` `1.27`) with a `Deployment` template whose metadata name and `app` label use the release name.
- Default to `1` replica, container `app`, image `nginx:1.27`, and container port `80`.
- In `~/cka-mock/release/lab.yaml`, set `replicas` to `2`.

Work from `~/cka-mock/release` and create `agent/Chart.yaml`, `agent/values.yaml`, `agent/templates/deploy.yaml`, and `lab.yaml`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

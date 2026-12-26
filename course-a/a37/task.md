Prepare `controlplane` for `cri-dockerd` and required kernel networking parameters.

- Install the package `~/cri-dockerd.deb` on `controlplane`, then enable and start `cri-docker.service`.
- Configure and persist the following kernel parameters across reboots:
  - `net.bridge.bridge-nf-call-iptables` = `1`
  - `net.ipv6.conf.all.forwarding` = `1`
  - `net.ipv4.ip_forward` = `1`
  - `net.netfilter.nf_conntrack_max` = `131072`

Select **Check** when finished.

<details><summary>Tip</summary>

Install the local `.deb` package with `dpkg`, enable and start the systemd unit, and write persistent settings under `/etc/sysctl.d/` before reloading with `sysctl --system`.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Kubernetes node networking and CRI adapters require persistent sysctl forwarding and bridge settings in /etc/sysctl.d/ as well as an enabled and started runtime shim systemd service.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **container runtimes**. Choose [Container Runtimes](https://kubernetes.io/docs/setup/production-environment/container-runtimes/), then use Ctrl+F for `net.ipv4.ip_forward`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Install and enable cri-dockerd**

```bash
dpkg -i ~/cri-dockerd.deb
dpkg -s cri-dockerd
systemctl daemon-reload
systemctl enable --now cri-docker.service
systemctl is-enabled cri-docker.service
systemctl status cri-docker.service --no-pager
```{{copy}}

If `docker.service` is absent on this containerd host, `cri-docker.service` may exit after attempting to connect to the Docker socket while remaining enabled and recorded as started.

**02   Persist and apply kernel parameters**

```bash
cat <<'EOF' > /etc/sysctl.d/99-k8s-cri.conf
net.bridge.bridge-nf-call-iptables = 1
net.ipv6.conf.all.forwarding = 1
net.ipv4.ip_forward = 1
net.netfilter.nf_conntrack_max = 131072
EOF
sysctl --system
sysctl -n net.bridge.bridge-nf-call-iptables net.ipv6.conf.all.forwarding net.ipv4.ip_forward net.netfilter.nf_conntrack_max
```{{copy}}

Writing a `.conf` file in `/etc/sysctl.d/` persists the parameters across reboots while `sysctl --system` applies them immediately.

**Systemd unit and sysctl verification summary**

```yaml
systemd:
  unit: cri-docker.service
  enabled: true
sysctl:
  net.bridge.bridge-nf-call-iptables: 1
  net.ipv6.conf.all.forwarding: 1
  net.ipv4.ip_forward: 1
  net.netfilter.nf_conntrack_max: 131072
```{{copy}}

</details>

Terminal help: startexam help A37

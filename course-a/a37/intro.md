Prepare `controlplane` for `cri-dockerd` and required kernel networking parameters.

- Install the package `~/cri-dockerd.deb` on `controlplane`, then enable and start `cri-docker.service`.
- Configure and persist the following kernel parameters across reboots:
  - `net.bridge.bridge-nf-call-iptables` = `1`
  - `net.ipv6.conf.all.forwarding` = `1`
  - `net.ipv4.ip_forward` = `1`
  - `net.netfilter.nf_conntrack_max` = `131072`

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

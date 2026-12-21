#### Use source ~/fault/env on the host. Upgrade exam-control-plane in kind-exam from v1.37.0 to v1.37.1. Use the verified kubeadm.next, kubelet.next and kubectl.next binaries under /root inside that node. Keep the worker at its original version and return both nodes Ready and schedulable.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.

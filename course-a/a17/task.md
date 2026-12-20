## A17 · Find the file a component actually reads

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A teammate edited a kubeconfig and restarted kubelet, yet scheduler authentication still fails. Locate the client file, the process that consumes it and the evidence that proves a reload.

**Question**

Static manifest filename and default client filename for the scheduler

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A17.answer`

Select **Check** after solving. For details run `verifyexam A17`. Read the prompt again with `cat ~/A17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the container ID before and after a controlled restart and check the leader’s renewTime. Restarting kubelet alone may leave a healthy container running with the previous credentials.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Inventory manifests, service flags, CA files and the datastore separately. A snapshot recovers API objects but cannot recreate host-only signing keys. Confirm which trust material survives before rebuilding.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **cluster troubleshooting**. Choose [Troubleshooting Clusters](https://kubernetes.io/docs/tasks/debug/debug-cluster/), then use Ctrl+F for `control plane nodes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A17.answer`

```plain
kube-scheduler.yaml scheduler.conf
```{{copy}}

**01   Trace the host path into the container**

```bash
sudo -i
cd /etc/kubernetes
grep -nE 'kubeconfig|mountPath|hostPath|path:' manifests/kube-scheduler.yaml
ls -l scheduler.conf controller-manager.conf admin.conf kubelet.conf
systemctl cat kubelet
```{{copy}}

Read the argument in the manifest. Match its container path to a volumeMount, then follow the volume name to hostPath. A similarly named file in the operator’s home directory can safely change without affecting this component.

Common host location · What you can establish  

/etc/kubernetes/manifests · Static Pod definitions for the API, controller manager, scheduler and local etcd. Check staticPodPath before assuming this location.  

/etc/kubernetes/pki · API leaves, cluster CA, front proxy trust, service-account keys and the separate etcd subtree. Identify the issuer before replacing a leaf.  

/etc/kubernetes/*.conf · admin.conf serves an administrator. scheduler.conf, controller-manager.conf and kubelet.conf give distinct clients their identities.  

/var/lib/kubelet · config.yaml, instance-config.yaml, kubeadm-flags.env and the pki directory. Compare startup flags with the loaded configuration.  

Runtime and network · Check /etc/containerd/config.toml, /etc/crictl.yaml, /etc/cni/net.d and /opt/cni/bin. Confirm actual systemd units and socket.  

Data and logs · Verify the actual etcd mount, often /var/lib/etcd. Inspect /var/log/pods and /var/log/containers for logs when the API path is broken.  

**02   Verify the correct reader**

```bash
crictl ps -a --name kube-scheduler
kubectl --kubeconfig=admin.conf -n kube-system get lease kube-scheduler -o yaml
```{{copy}}

Compare the container ID before and after a controlled restart and check the leader’s renewTime. Restarting kubelet alone may leave a healthy container running with the previous credentials.

**Find the kubelet’s watched directory**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
staticPodPath: /etc/kubernetes/manifests
```

</details>

Terminal help: `startexam help A17`

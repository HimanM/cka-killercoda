- Connect to worker node `node01` and locate kubelet's configured `staticPodPath` without changing the kubelet configuration.
- Place a static Pod manifest in that directory for Pod `node-agent` in namespace `edge-node` running image `busybox:1.36` with a `sleep 3600` command.
- Verify that mirror Pod `node-agent-node01` in namespace `edge-node` is `Ready` on `node01`.

Select **Check** when finished.

<details><summary>Tip</summary>

Read staticPodPath from kubelet's config file on node01 instead of assuming the path, and verify the mirror Pod name includes the node hostname suffix.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check kubelet's configured staticPodPath on the target worker node rather than assuming a path, place a valid Pod manifest there, and confirm kubelet registers the corresponding mirror Pod in the API.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **static pods**. Choose [Create static Pods](https://kubernetes.io/docs/tasks/configure-pod-container/static-pod/), then use Ctrl+F for `staticPodPath`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect kubelet staticPodPath on node01**

```bash
ssh node01 'grep staticPodPath /var/lib/kubelet/config.yaml'
```{{copy}}

**02   Write the static Pod manifest into staticPodPath on node01**

**node-agent.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: node-agent
  namespace: edge-node
spec:
  containers:
    - name: node-agent
      image: busybox:1.36
      command: [sh, -c, sleep 3600]
```{{copy}}

```bash
ssh node01 'cat > /etc/kubernetes/manifests/node-agent.yaml' < node-agent.yaml
kubectl -n edge-node wait pod/node-agent-node01 --for=condition=Ready --timeout=120s
kubectl -n edge-node get pod node-agent-node01 -o wide
```{{copy}}

</details>

Terminal help: startexam help W38

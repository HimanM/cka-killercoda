## L32b · Name resolution and proxy bootstrap

Network 20   /   A new kube-proxy-free cluster has no Service forwarding. Cilium tries the Kubernetes Service IP during startup.

Adapted lab. Offline bootstrap case. Inspect ~/bootstrap.txt. Correct ~/values.yaml for direct API access without reintroducing kube-proxy. Use unquoted keys. Do not replace the outer CNI.

Select **Check** after solving. For details run `verifyexam L32b`. Read the prompt again with `cat ~/L32b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the advertised endpoint before Service forwarding is available.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify the component implementing virtual IPs. A replacement agent can be healthy without kube-proxy, but it needs a direct API endpoint during bootstrap. Check its effective mode and a real Service request.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **virtual IPs service proxies**. Choose [Virtual IPs and Service Proxies](https://kubernetes.io/docs/reference/networking/virtual-ips/), then use Ctrl+F for `Proxy modes`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

```bash
cat ~/bootstrap.txt
vi ~/values.yaml
```{{copy}}

Keep kubeProxyReplacement true and set k8sServiceHost to 192.0.2.11 and k8sServicePort to 6443.

**Follow the Service port to the target port**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  selector:
    app: api
  ports:
    - name: http
      port: 80
      targetPort: 8080
```

</details>

Terminal help: `startexam help L32b`

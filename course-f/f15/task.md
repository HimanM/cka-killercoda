In namespace `studio`, expose Deployment `web` via ClusterIP Service `web` on TCP port `80` targeting port `8080`. Save the three `web` Pod IPv4 addresses in numeric order to `~/ips.txt`, with `IP_ADDRESS` as the first line.

Select **Check** when finished.

<details><summary>Tip</summary>

A lexical sort puts .10 before .2. Inspect the selector before exporting the list.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

A Service virtual IP represents the frontend. Read each matching Pod’s status for backend addresses. Sort numeric address components before adding the header.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `custom-columns`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Match the deployment**

```bash
kubectl -n studio get deploy web -o yaml
kubectl -n studio get pods --show-labels -o wide
kubectl -n studio expose deploy web --port=80 --target-port=8080
kubectl -n studio get endpointslice -l kubernetes.io/service-name=web
```{{copy}}

The Deployment selector identifies app=web. The unrelated Pod is in the same namespace, so exporting every address would produce an extra line.

**02   Write the header once**

```bash
echo IP_ADDRESS > ~/ips.txt
kubectl -n studio get pods -l app=web --no-headers \
  -o custom-columns=IP:.status.podIP | sort -V >> ~/ips.txt
cat ~/ips.txt
wc -l ~/ips.txt
```{{copy}}

GNU sort -V compares digit runs numerically for these IPv4 values. Append the three results after the header. Verify four lines and compare the addresses with the EndpointSlice.

**Backend address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
status:
  podIP: 10.244.1.15
```

</details>

Terminal help: startexam help F15

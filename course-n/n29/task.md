In namespace `studio`, restore access to the existing Pod `front` through Service `front` without editing Service `front` or replacing either object:
- Preserve label `track=live` on Pod `front`.
- Forward `localhost:18080` to Service `front` port `80` and save the exact HTTP response body to `~/front.txt`.

Select **Check** when finished.

<details><summary>Tip</summary>

A port-forward selects a Pod. If no Pod matches the Service, the forward can stall while the server itself is healthy.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Separate selector matching from port translation. A successful port-forward alone cannot establish that the normal Service path works.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **use port forwarding to access applications in a cluster**. Choose [Use Port Forwarding to Access Applications in a Cluster](https://kubernetes.io/docs/tasks/access-application-cluster/port-forward-access-application-cluster/), then use Ctrl+F for `service/`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Restore the selected endpoint**

```bash
kubectl -n studio get svc front -o yaml
kubectl -n studio get pods --show-labels
kubectl -n studio get endpointslice
kubectl -n studio label pod front app=front
kubectl -n studio get endpointslice
```{{copy}}

The Service selects app=front. The running Pod has only track=live. Add the matching key, preserving track and the original Pod identity. Wait for a ready endpoint.

**02   Test both paths**

```bash
kubectl -n studio port-forward svc/front 18080:80
```{{copy}}

Keep the forward running. In a second terminal on the same host, run the following commands.

```bash
curl -fsS http://127.0.0.1:18080/ > ~/front.txt
cat ~/front.txt
kubectl -n studio exec front -- wget -T 4 -qO- http://front.studio.svc.cluster.local
```{{copy}}

Use the full Service name because front alone can resolve to the local Pod. Compare both results, then stop the forward with Ctrl+C. Check validates the saved body and an independent in-cluster request. The required local port is a practice instruction and is not recorded after the process exits.

**Pod labels**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
metadata:
  labels:
    app: front
    track: live
```

</details>

Terminal help: startexam help N29

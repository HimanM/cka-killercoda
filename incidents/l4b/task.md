## L4b · First fix selection, then the socket

Repair 07   /   Slice addresses now exist. Requests to Service port 80 fail while a direct connection to Pod port 8080 succeeds.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L4b`. Read the prompt again with `cat ~/L4b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service target with the actual container port.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod catalog --show-labels
kubectl -n shop get svc catalog -o yaml
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"ports":[{"port":80,"targetPort":8080}]}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.ports[0].targetPort to 8080. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

</details>

Terminal help: `startexam help L4b`

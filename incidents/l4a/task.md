## L4a · First fix selection, then the socket

Repair 06   /   Service catalog has an IP but its slices contain no addresses. The intended Pods are Ready and carry app=catalog.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L4a`. Read the prompt again with `cat ~/L4a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service selector with the labels on the live Pod.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod catalog --show-labels
kubectl -n shop get svc catalog -o yaml
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"selector":{"app":"catalog"}}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.selector.app to catalog. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

</details>

Terminal help: `startexam help L4a`

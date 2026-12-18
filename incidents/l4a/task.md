## L4a · First fix selection, then the socket

Repair 06   /   Service catalog has an IP but its slices contain no addresses. The intended Pods are Ready and carry app=catalog.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L4a`. Read the prompt again with `cat ~/L4a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service selector with the labels on the live Pod.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod --show-labels
kubectl -n shop edit svc catalog
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -O- http://catalog.shop/
```{{copy}}

Set spec.selector.app to catalog. For L27a change track to stable.

</details>

Terminal help: `startexam help L4a`

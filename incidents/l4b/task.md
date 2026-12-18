## L4b · First fix selection, then the socket

Repair 07   /   Slice addresses now exist. Requests to Service port 80 fail while a direct connection to Pod port 8080 succeeds.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam L4b`. Read the prompt again with `cat ~/L4b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service target with the actual container port.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod catalog -o yaml
kubectl -n shop edit svc catalog
kubectl -n tools exec probe -- wget -O- http://catalog.shop/
```{{copy}}

Leave port 80. Set targetPort to 8080 for L4b or web for L27b.

</details>

Terminal help: `startexam help L4b`

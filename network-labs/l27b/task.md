## L27b · Which Service field changed?

Network 07   /   The Service refers to named target http. The new Pods declare only the port name web on 8080.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. Keep a named target port.

Select **Check** after solving. For details run `verifyexam L27b`. Read the prompt again with `cat ~/L27b.txt`. Verify runtime behavior separately.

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

Terminal help: `startexam help L27b`

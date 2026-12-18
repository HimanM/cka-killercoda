## L27b · Which Service field changed?

Network 07   /   The Service refers to named target http. The new Pods declare only the port name web on 8080.

Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. Keep a named target port.

Select **Check** after solving. For details run `verifyexam L27b`. Read the prompt again with `cat ~/L27b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Compare the Service target with the actual container port.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop get pod catalog --show-labels
kubectl -n shop get svc catalog -o yaml
kubectl -n shop patch svc catalog --type=merge -p '{"spec":{"ports":[{"port":80,"targetPort":"web"}]}}'
kubectl -n shop get endpointslice
kubectl -n tools exec probe -- wget -T 3 -O- http://catalog.shop/
```{{copy}}

Alternatively, use kubectl -n shop edit svc catalog and set spec.ports[0].targetPort to web. Keep port 80. The endpoint can appear before the Service starts forwarding. Retry the last request from the same client until it returns ok.

</details>

Terminal help: `startexam help L27b`

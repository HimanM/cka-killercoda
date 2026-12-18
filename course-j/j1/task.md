## J1 · Network triage on one sheet

Client probe in tools cannot open web.shop on TCP 80. Decide what to inspect in the first two minutes. Assume the client image has wget and nslookup. Run each test from that client.

Repair the existing Service web in shop. Preserve port 80. Test from tools/probe.

Select **Check** after solving. For details run `verifyexam J1`. Read the prompt again with `cat ~/J1.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Read the labels in shop. Test from tools/probe.

</details>

<details><summary>Solution and commands</summary>

```bash
kubectl -n shop edit svc web
kubectl -n tools exec probe -- wget -O- http://web.shop/
```{{copy}}

Set spec.selector.app to web.

</details>

Terminal help: `startexam help J1`

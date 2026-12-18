## X15b · Policy directions and port translation

B   The frontend Service exposes 80 and sends to 8080. An ingress policy permits only TCP 80 on the server Pods. Direct access to 8080 fails from an otherwise eligible Pod.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Transport and port to allow at the server Pod

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X15b.answer`

Select **Check** after solving. For details run `verifyexam X15b`. Read the prompt again with `cat ~/X15b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Replies to an allowed connection are implicitly permitted. Avoid adding a reverse-direction rule for arbitrary new connections just to permit the response.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/X15b.answer`

```plain
TCP 8080
```{{copy}}

**Answer B   Inspect the receiving port**

```bash
kubectl -n shop get svc api -o yaml
kubectl -n shop describe netpol api-in
kubectl -n shop edit netpol api-in
```{{copy}}

Correct the ingress port to 8080 on the receiving Pod. Test the direct listener and the Service separately. Confirm a nonmatching client still fails.

Replies to an allowed connection are implicitly permitted. Avoid adding a reverse-direction rule for arbitrary new connections just to permit the response.

</details>

Terminal help: `startexam help X15b`

## L38b · Migrate one path without losing the host

Gateway 10   /   A route reports healthy status. Sending a request directly to the IP returns 404.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the missing HTTP header name and its baseline host

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L38b.answer`

Select **Check** after solving. For details run `verifyexam L38b`. Read the prompt again with `cat ~/L38b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L38b.answer`

```plain
Host app.example.com
```{{copy}}

```bash
curl -i http://127.0.0.1:8888/
curl -i -H 'Host: app.example.com' http://127.0.0.1:8888/
```{{copy}}

The first request uses the numeric address as its Host. If the second reaches web, keep the hostname constraint and correct the client or DNS. If both fail, trace the selected listener and route path.

List any controller-specific annotations before migration. Authentication, rewrites and timeouts may require separately supported features.

</details>

Terminal help: `startexam help L38b`

## L31b · No outside address and an HTTP error

Network 15   /   The controller returns 404 for one host and 503 for another. Neither reaches the application.

Adapted lab. Repair the Ingress shop/store for store.lab path /store (Prefix) to web:80. Preserve other.lab and restore the web Service selector. This is an object and backend exercise. No external ingress controller is assumed.

Select **Check** after solving. For details run `verifyexam L31b`. Read the prompt again with `cat ~/L31b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Check both the routing rule and the backend endpoints.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the class, Host header and path type before editing a backend. A default response means a listener answered. Test the requested path plus an adjacent path to detect an overly broad match.

**Find it from kubernetes.io**

Open kubernetes.io and use **Search this site**. Enter **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `pathType`.

**Worked solution**

```bash
kubectl -n shop edit ingress store
kubectl -n shop edit svc web
kubectl -n shop exec probe -- wget -O- http://web/
```{{copy}}

Change stores.lab to store.lab and /shop to /store. Set the web Service selector to app=web.

</details>

Terminal help: `startexam help L31b`

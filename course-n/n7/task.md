## N7 · Route an Ingress by host and path

Expose shop/api on Service port 80 at store.lab/api using the existing public IngressClass. Terminate HTTPS with the existing shop/store-tls Secret. Preserve the path.

Create Ingress store using the stated references. This is an object exercise. The controller and certificate are hypothetical.

Select **Check** after solving. For details run `verifyexam N7`. Read the prompt again with `cat ~/N7.txt`. Verify runtime behavior separately.

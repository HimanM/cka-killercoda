## P17 · Build a namespace-specific overlay

Use F2’s web Deployment and the base/kustomization.yaml from P4. Create west-web and a matching Service in dev. Add team=orders to the template, set HOST to the final Service name and read a generated ConfigMap. Keep base unchanged.

Work from ~/cka-mock/05. Name the overlay west. Put COLOR=blue in generated flags and import it via envFrom.

Select **Check** after solving. For details run `verifyexam P17`. Read the prompt again with `cat ~/P17.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

env.yaml is a patch. List it under patches, not resources. The existing container name determines which item is merged. HOST is an ordinary string. The next page shows how to replace it with the final Service name.

</details>

<details><summary>Solution and commands</summary>

**01   Prepare a separate directory**

```bash
mkdir west
ls base
vi west/service.yaml
vi west/env.yaml
```{{copy}}

Save the following two files. The original identity is web in shop. The overlay in P18 transforms the namespace and prefix. Use an isolated dev namespace with no other app=web backends.

**west/service.yaml**

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
  namespace: shop
spec:
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 80
```{{copy}}

**west/env.yaml   /   patch**

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: shop
spec:
  template:
    spec:
      containers:
        - name: nginx
          env:
            - name: HOST
              value: placeholder
          envFrom:
            - configMapRef:
                name: flags
```{{copy}}

env.yaml is a patch. List it under patches, not resources. The existing container name determines which item is merged. HOST is an ordinary string. The next page shows how to replace it with the final Service name.

</details>

Terminal help: `startexam help P17`

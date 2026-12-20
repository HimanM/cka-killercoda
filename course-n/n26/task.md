## N26 · Install an Ingress controller deliberately

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A new lab has no IngressClass. The assignment specifies Traefik and requests a non-default class. Confirm the chart accepts the intended values before installing. Reuse an existing controller on a managed cluster.

**Question**

Should the class be default? Give true or false followed by the Ingress spec field selecting a class

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/N26.answer`

Select **Check** after solving. For details run `verifyexam N26`. Read the prompt again with `cat ~/N26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Exact is case-sensitive. Prefix matches path elements. ImplementationSpecific delegates behavior to the controller. Verify /app, /app/orders and /apple. Presence of the Ingress API alone provides no HTTP proxy.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Find the controller responsible for the class. An Ingress object alone does not start a proxy. Confirm one controller owns the requested class and test traffic with the specified host.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **ingress**. Choose [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), then use Ctrl+F for `IngressClass`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/N26.answer`

```plain
false ingressClassName
```{{copy}}

**01   Look for existing ownership**

```bash
alias k=kubectl
k get ingressclass
k get ingress -A
k get deploy,svc -A
helm list -A
helm repo add traefik https://traefik.github.io/charts
helm repo update traefik
helm show values traefik/traefik --version 43.3.0 | less
```{{copy}}

**02   Render a reusable values file**

**traefik-values.yaml**

```yaml
providers:
  kubernetesIngress:
    enabled: true
ingressClass:
  enabled: true
  isDefaultClass: false
  name: traefik
```{{copy}}

```bash
helm template edge traefik/traefik --version 43.3.0 \
  -n traefik -f traefik-values.yaml > /tmp/edge.yaml
grep -A14 '^kind: IngressClass' /tmp/edge.yaml
helm install edge traefik/traefik --version 43.3.0 \
  -n traefik --create-namespace -f traefik-values.yaml
k -n traefik get pods,svc
k get ingressclass traefik -o yaml
```{{copy}}

**03   Bind and test**

Set spec.ingressClassName to traefik in the N7 example, matching the requested port and host. For TLS, create the Secret in the Ingress namespace, list the hostname in tls.hosts and reference its secretName. Check the controller’s frontend and the application’s Service separately.

Exact is case-sensitive. Prefix matches path elements. ImplementationSpecific delegates behavior to the controller. Verify /app, /app/orders and /apple. Presence of the Ingress API alone provides no HTTP proxy.

</details>

Terminal help: `startexam help N26`

# K7 · Answers B1 to B3  /  restore access

## Answer B1   Preserve ClusterIP

```bash
kubectl -n repair get svc front -o wide
kubectl -n repair patch svc front --type=json -p='[
  {"op":"replace","path":"/spec/selector/app","value":"web"},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":80}
]'
kubectl -n repair get endpointslice -l kubernetes.io/service-name=front
```

The launcher supplies both clients. Wait for readiness and test both clients with K8 before applying the policy.

## Answer B2   Generate the key reference

```bash
kubectl -n repair patch cm mode --type=merge -p '{"data":{"MODE":"prod"}}'
kubectl -n repair set env deploy/web -c nginx --from=configmap/mode
kubectl -n repair rollout status deploy/web
kubectl -n repair exec deploy/web -- printenv MODE
```

The supplied ConfigMap contains one key. The command produces a valueFrom reference to that key. Verify prod in the new container. For a multi-key map, select only the required key.

## Answer B3   Bind the existing ServiceAccount

```bash
kubectl -n repair create role observe --verb=get,list --resource=pods
kubectl -n repair create rolebinding audit-read --role=observe \
  --serviceaccount=repair:audit
kubectl -n repair auth can-i list pods --as="system:serviceaccount:repair:audit"
kubectl -n repair auth can-i get secrets \
  --as="system:serviceaccount:repair:audit"
```

> **Tip** Expect yes and no. The Role name and RoleBinding name are different. RoleBindings reference a Role or ClusterRole, while the subjects identify who receives its permissions.


# K8 · Answers B4 and B5  /  verify the fix

## Answer B4   Run the tests before and after applying

**web-in.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-in
  namespace: repair
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: client
      ports:
        - port: 80
          protocol: TCP
```

```bash
k -n repair exec good -- wget -T 3 -O- http://front/
k -n repair exec bad -- wget -T 3 -O- http://front/
k apply -f web-in.yaml
k -n repair exec good -- wget -T 3 -O- http://front/
k -n repair exec bad -- wget -T 3 -O- http://front/
```

Before applying the policy both should work. After enforcement, good should return the NGINX page and bad should fail. Wait for policy propagation and retry with new connections. Confirm no competing policy permits the traffic.

## Answer B5   Preserve the earlier environment

```bash
kubectl -n repair set resources deployment/web -c nginx \
  --requests=cpu=100m --limits=memory=128Mi
kubectl -n repair rollout status deployment/web
kubectl -n repair exec deploy/web -- printenv MODE
kubectl -n repair get deployment web -o yaml
```

> **Tip** Check HTTP, prod, denied Secret read, policy behavior and resources. In a standalone q10 attempt, skip the MODE check because q7 was never assigned.

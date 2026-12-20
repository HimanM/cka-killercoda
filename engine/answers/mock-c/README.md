# K11 · Answers C1 to C3  /  reach the backend

## 01   Compare the labels with the selector

```bash
k -n pathlab get pods --show-labels
k -n pathlab get svc entry -o yaml
k -n pathlab patch svc entry \
  --type=merge -p '{"spec":{"selector":{"app":"echo"}}}'
k -n pathlab get endpointslices -l kubernetes.io/service-name=entry -o yaml
```

The Service generator selected app=entry. The Deployment uses app=echo. After reconciliation the address can appear with port 8081. The HTTP process listens on 80.

## 02   Retain the Service IP and frontend port

```bash
k -n pathlab patch svc entry --type=json \
  -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":80}]'
k -n pathlab get endpointslices -l kubernetes.io/service-name=entry -o yaml
k -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```

Before C3 the outsider should receive the nginx page. The probe may still fail because isolate selects its egress. Keep this baseline so the later negative test has meaning.

## 03   Limit the backend

**echo-in.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: echo-in
  namespace: pathlab
spec:
  podSelector:
    matchLabels:
      app: echo
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: probe
      ports:
        - protocol: TCP
          port: 80
```

> **Tip** Apply with k apply -f echo-in.yaml. A lone podSelector selects peers in the policy namespace. Repeat the outsider request. It should fail once the policy is enforced.


# K12 · Answers C4 and C5  /  allow DNS and HTTP

## 04 and 05   Keep the two destinations separate

**probe-out.yaml**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: probe-out
  namespace: pathlab
spec:
  podSelector:
    matchLabels:
      role: probe
  policyTypes:
    - Egress
  egress:
    - to:
        - podSelector:
            matchLabels:
              app: echo
      ports:
        - protocol: TCP
          port: 80
    - to:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: kube-system
          podSelector:
            matchLabels:
              k8s-app: kube-dns
      ports:
        - protocol: UDP
          port: 53
        - protocol: TCP
          port: 53
```

```bash
k -n pathlab apply -f probe-out.yaml
k -n pathlab get netpol
k -n pathlab exec probe -- nslookup entry.pathlab
k -n pathlab exec probe -- wget -T 3 -O- http://entry/
k -n pathlab exec outsider -- nslookup entry.pathlab
k -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```

For q14 alone, use only the first rule and test HTTP against the numeric Service IP. DNS is still isolated. For q15 keep that rule and add DNS. Both clients should resolve entry. Only probe should receive the page.

> **Tip** Keep isolate. Allowed traffic is additive across policies in the same direction. Score policy fields and observed traffic separately.

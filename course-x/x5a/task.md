In namespace `shop`, `1` of `3` Pods backing Service `api` listens on port `8081` during a rolling upgrade while the other `2` listen on port `8080`. All `3` Pods declare container port name `http`. Prevent intermittent failures without splitting the Service.

In namespace `shop`, repair Service `api` in place and check each numeric EndpointSlice port against the named container port.

Select **Check** when finished.

<details><summary>Tip</summary>

When one request in three fails, inspect every endpoint and port group before changing CoreDNS. Session affinity and connection reuse can hide a bad replica.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare loopback, Pod IP and Service access in order. Containers in one Pod share a network namespace. A loopback-only listener can answer locally while peers fail, and a second process cannot own the same socket.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `Pods working`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Let the named port resolve per Pod**

```bash
alias k=kubectl
k -n shop get svc api -o yaml
k -n shop get pods -l app=api -o yaml | grep -E 'containerPort|name: http'
k -n shop patch svc api --type=json \
  -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":"http"}]'
k -n shop get endpointslices -l kubernetes.io/service-name=api -o yaml
```{{copy}}

Verify index zero and protocol before patching. Look for the correct address groups and both port values across slices. Test each backend and make multiple fresh Service requests.

**Compare the EndpointSlice backend port and readiness**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
ports:
  - port: 8080
    protocol: TCP
endpoints:
  - addresses: ["10.244.2.8"]
    conditions:
      ready: true
```

</details>

Terminal help: startexam help X5a

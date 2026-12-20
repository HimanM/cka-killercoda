## J6 · Three different failures in one Service

Service track in trace-one should reach store on its named port http. The Pod has label app=catalog and port http is 80. The Service currently selects app=track and sends requests to 8080. Explain why Ready alone cannot prove the fix.

Repair track in place. The store Pod and a probe are provided.

Select **Check** after solving. For details run `verifyexam J6`. Read the prompt again with `cat ~/J6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The slice port name can still read 80-8080 because it comes from the Service port name. Read the numeric port. The legacy Endpoints API was deprecated in v1.33.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the selector with live Pod labels and inspect endpoint addresses. An empty slice explains an unreachable Service even when its ClusterIP exists. Preserve the Service IP and check the selected port after endpoints appear.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debug services**. Choose [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), then use Ctrl+F for `EndpointSlices`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**Take a repeatable measurement**

```bash
alias k=kubectl
k -n trace-one get svc track -o yaml
k -n trace-one get pod store --show-labels
k -n trace-one get endpointslice -l kubernetes.io/service-name=track -o yaml
```{{copy}}

Compare every slice. The table records a v1.37 EndpointSlice controller run. The lab supplied the Pod IP and readiness transitions to the API. No HTTP server ran in this experiment.

Step · Observed controller output  

Wrong selector · The slice had an empty endpoint list and no resolved port.  

Selector fixed · 10.244.8.22 appeared, ready false, port 8080.  

Pod became Ready · 10.244.8.22 remained, ready true, still port 8080.  

Named target applied · 10.244.8.22 remained ready. The port changed to 80.  

**Repair the two independent fields**

```bash
alias k=kubectl
k -n trace-one edit svc track
k -n trace-one get endpointslices -o wide
k -n trace-one describe pod store
k -n trace-one edit svc track
k -n trace-one get endpointslice -l kubernetes.io/service-name=track -o yaml
```{{copy}}

First set selector.app to catalog. Next set the intended port’s targetPort to http. Inspect the slice after each edit. Investigate readiness failures at the Pod. Retest http://track.trace-one:80/ from the original client.

The slice port name can still read 80-8080 because it comes from the Service port name. Read the numeric port. The legacy Endpoints API was deprecated in v1.33.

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

Terminal help: `startexam help J6`

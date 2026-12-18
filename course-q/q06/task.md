## q6 · Application repair

Repair Service front in place. Keep its original cluster IP and type. Select only app=web and forward TCP 80 to numeric target 80. Test with a client.

Keep the original web Deployment and clients. Verify the intended behavior in addition to the object.

Select **Check** after solving. For details run `verifyexam q6`. Read the prompt again with `cat ~/q6.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Run each command separately. For the full set, grade with verifyexam cka-mock 2. See K17 for the answer key and check live behavior separately.

</details>

<details><summary>Solution and commands</summary>

Answer B1   Preserve ClusterIP

```bash
kubectl -n repair get svc front -o wide
kubectl -n repair patch svc front --type=json -p='[
  {"op":"replace","path":"/spec/selector/app","value":"web"},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":80}
]'
kubectl -n repair get endpointslice -l kubernetes.io/service-name=front
```{{copy}}

The launcher supplies both clients. Wait for readiness and test both clients with K8 before applying the policy.

</details>

Terminal help: `startexam help q6`

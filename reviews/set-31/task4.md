## L45b · Wrong identity and stale observations

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Gateway 24   /   The route has generation 5 but its Accepted condition describes generation 3. It still says True.

**Question**

Can this True condition be trusted? Give yes/no and the generation it must report

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L45b.answer`

Select **Check** after solving. For details run `verifyexam L45b`. Read the prompt again with `cat ~/L45b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare observedGeneration with the current object generation and select the matching parent and controller. A previous success can outlive a failed edit. Retest the current rule through the intended listener.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **gateway API**. Choose [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), then use Ctrl+F for `Request flow`. Check the installed version with kubectl explain.

[HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/)

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L45b.answer`

```plain
no 5
```{{copy}}

```bash
alias k=kubectl
k -n cka-gw get httproute web-route -o yaml
k -n envoy-gateway-system get deploy,pods
k -n envoy-gateway-system logs deploy/envoy-gateway --tail=50
```{{copy}}

The answer concerns old input. Compare the matching parent, controller and condition. Restore the failed watch or rollout indicated by events. Verify observedGeneration advances to 5 or the latest generation before testing the changed path.

Editing status fabricates evidence and cannot reconfigure the proxy. Repair the controller’s ability to observe the desired state.

</details>

Terminal help: `startexam help L45b`

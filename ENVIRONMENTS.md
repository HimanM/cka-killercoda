# Standalone environment matrix

Use a fresh session for each ID. In written sets the original decision version is used instead. See README for prerequisites.

| ID | Environment | Practical task and scope |
| --- | --- | --- |
| [B1](course-b/b1/task.md) | kind | Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe. |
| [B2](course-b/b2/task.md) | kind | Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. |
| [B3](course-b/b3/task.md) | kind | Restore DNS selection in kube-system. Keep the original Service and test resolution from drill/probe. |
| [B4](course-b/b4/task.md) | kind | Restore API readiness on exam-control-plane. Inspect the static Pod and etcd listener. Keep the same data and original cluster identity. A known-good copy is in /root/api.original on the node. |
| [B5](course-b/b5/task.md) | kind | Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. |
| [B6](course-b/b6/task.md) | kind | Recover scheduling from the displaced manifest in /root on exam-control-plane. Allow drill/waiting to schedule normally. |
| [J1](course-j/j1/task.md) | cluster | Repair the existing Service web in shop. Preserve port 80. Test from tools/probe. |
| [J2](course-j/j2/task.md) | kind | Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. |
| [J3](course-j/j3/task.md) | kind | Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. |
| [J7](course-j/j7/task.md) | kind | Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. |
| [J9](course-j/j9/task.md) | kind | In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host. |
| [J10](course-j/j10/task.md) | cluster | Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop. |
| [J11](course-j/j11/task.md) | kind | Recover the looping CoreDNS deployment. A working Corefile is available in ~/fault/Corefile. Restart CoreDNS after repair. |
| [J15](course-j/j15/task.md) | cluster | Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop. |
| [J28](course-j/j28/task.md) | kind | Adapted lab. Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN. |
| [L1a](incidents/l1a/task.md) | cluster | Adapted lab. This cluster uses a 2100m namespace CPU quota to model the worker budget. Reduce each of three shop/web requests to the largest equal number of millicores that fits. Keep the quota. Actual scheduling depends on the worker CPU. |
| [L1b](incidents/l1b/task.md) | cluster | In shop, finish the web rollout with three updated replicas. Keep the three-slot quota. Allow zero surge and at most one unavailable. |
| [L2a](incidents/l2a/task.md) | kind | exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration. |
| [L2b](incidents/l2b/task.md) | cluster | Remove only queue.example/approved on shop/job. Preserve queue.example/security and the Pod UID. The remaining gate deliberately keeps this Pod unscheduled. |
| [L3a](incidents/l3a/task.md) | cluster | Inspect previous app logs for shop/checkout. Save those logs to ~/previous.log and fix the Deployment so both containers are Ready. Keep the app and sidecar names. |
| [L3b](incidents/l3b/task.md) | cluster | Recover shop/web with nginx:1.27 without adding credentials. |
| [L4a](incidents/l4a/task.md) | cluster | Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. |
| [L4b](incidents/l4b/task.md) | cluster | Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. |
| [L5a](incidents/l5a/task.md) | cluster | In tools, fix Deployment probe-client HEALTH_URL to http://api.shop/ and confirm its logs show ok. Keep clients in their own namespaces. |
| [L5b](incidents/l5b/task.md) | kind | Restore DNS selection in kube-system. Keep the original Service and test resolution from drill/probe. |
| [L6a](incidents/l6a/task.md) | cluster | Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop. |
| [L6b](incidents/l6b/task.md) | cluster | Adapted lab. Offline Calico configuration case. Inspect ~/events.txt then fix node selection in ~/calico-node.yaml so the DaemonSet covers the listed worker. Validate locally. Do not install Calico. |
| [L7a](incidents/l7a/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L7b](incidents/l7b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L8a](incidents/l8a/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L8b](incidents/l8b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L9a](incidents/l9a/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L9b](incidents/l9b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L10a](incidents/l10a/task.md) | cluster | In shop replace the reports Pod using nodeSelector for the worker hostname. Keep PVC reports, its class and the mount at /reports. Use ~/reports.yaml as a starting point. |
| [L10b](incidents/l10b/task.md) | cluster | Restore the missing config volume source in shop. Make the reports Pod read prod from /config/mode. Preserve the bound PVC and its mount. |
| [L11a](incidents/l11a/task.md) | cluster | In shop repair the audit Role. Permit get on pods/log while retaining Pod read and denying Secret read. Keep the existing binding. |
| [L11b](incidents/l11b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [L12a](incidents/l12a/task.md) | cluster | Set a 50m CPU request on the proxy sidecar of shop/web. Preserve the app request and the CPU HPA. This exercise checks requests, even on a host without Metrics Server. |
| [L12b](incidents/l12b/task.md) | cluster | Adapted lab. Correct ~/queue.yaml to pass server dry-run using an External metric called queue_depth. Use minimum 1 on hosts without HPAScaleToZero. No external adapter is installed. |
| [L13a](incidents/l13a/task.md) | kind | Two nodes have pool=monitor. Make the agent DaemonSet cover both without changing either node. Retain its selector. |
| [L13b](incidents/l13b/task.md) | cluster | Fix the init container of Deployment shop/init-shop to use the actual db Service port. The main container must start. |
| [L14a](incidents/l14a/task.md) | cluster | In shop diagnose Deployment worker. Give it a 64Mi memory limit and keep the command, image and memory request unchanged. Verify a healthy replacement. |
| [L14b](incidents/l14b/task.md) | cluster | Reconcile shop/web with its ConfigMap without hardcoding MODE. Verify prod inside the running Pod. |
| [L15a](incidents/l15a/task.md) | cluster | Adapted lab. Repair the Ingress shop/store for store.lab path /store (Prefix) to web:80. Preserve other.lab and restore the web Service selector. This is an object and backend exercise. No external ingress controller is assumed. |
| [L15b](incidents/l15b/task.md) | gateway | Repair the certificate reference on the second HTTPS listener secure for store.lab. Use the supplied shop-tls Secret and preserve app.example.com. |
| [L16a](incidents/l16a/task.md) | gateway | Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach. |
| [L16b](incidents/l16b/task.md) | gateway | Repair the hostname of shop/orders so it matches listener secure on edge/edge. Confirm HTTPS using the supplied certificate. |
| [L17a](incidents/l17a/task.md) | cluster | Repair ~/widget.yaml using discovery and create shop/blue. Keep the installed CRD. |
| [L17b](incidents/l17b/task.md) | cluster | cert-manager is installed. Diagnose Certificate shop/site. Correct its issuerRef to the existing self-signed Issuer and verify Secret site-tls. |
| [L18a](incidents/l18a/task.md) | cluster | Repair release cd in shop from ~/chart. Use the chart’s recognized key for three server replicas. Verify Helm state and Ready replicas. |
| [L18b](incidents/l18b/task.md) | cluster | Adapted lab. Render ~/chart as cd in shop to ~/render.yaml. Omit the CRD but retain the Deployment. Inspect both the crds directory and the chart values. |
| [L19a](incidents/l19a/task.md) | cluster | In shop recover the unhealthy Deployment spare. Keep the three replicas across both workloads and the original PDB protecting app=web. A disruption must become possible. Do not drain the host. |
| [L19b](incidents/l19b/task.md) | kind | exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration. |
| [L20a](incidents/l20a/task.md) | cluster | In shop make both containers in Deployment logs share the writer’s log. Retain their commands. Prove the reader now prints invoice. |
| [L20b](incidents/l20b/task.md) | cluster | Make ~/rejected.yaml comply with restricted admission. Create shop/safe and keep the namespace policy. Use non-root UID 1000. |
| [L21a](incidents/l21a/task.md) | cluster | Rebind Released Retain volume exam-reports to shop/reports. Preserve the PV identity and data. Do not mount the training volume. |
| [L21b](incidents/l21b/task.md) | kind | Set fast as the only default StorageClass. Preserve slow and the original bound drill/history claim and volume. |
| [L22a](incidents/l22a/task.md) | cluster | Adapted lab. Use the training CA in ~/pki to issue server.crt for 10.0.0.12 with the existing server.key. Do not modify cluster PKI. |
| [L23a](incidents/l23a/task.md) | cluster | Adapted lab. Fix ~/west so kubectl kustomize ~/west emits dev/west-web using nginx:1.29. Preserve ~/base. |
| [L24a](network-labs/l24a/task.md) | kind | Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe. |
| [L24b](network-labs/l24b/task.md) | kind | Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster. |
| [L25a](network-labs/l25a/task.md) | kind | On exam-worker the host-local allocation range is artificially restricted. Repair /etc/cni/net.d/10-flannel.conflist using the original under /root and get drill/waiting online. Never clear existing leases. |
| [L25b](network-labs/l25b/task.md) | kind | Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. |
| [L26a](network-labs/l26a/task.md) | kind | Adapted lab. Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN. |
| [L26b](network-labs/l26b/task.md) | kind | Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80. |
| [L27a](network-labs/l27a/task.md) | cluster | Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. |
| [L27b](network-labs/l27b/task.md) | cluster | Repair the existing Service catalog in shop. Preserve port 80. Test from tools/probe. Keep a named target port. |
| [L28a](network-labs/l28a/task.md) | kind | Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact. |
| [L28b](network-labs/l28b/task.md) | kind | In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host. |
| [L29a](network-labs/l29a/task.md) | cluster | Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop. |
| [L29b](network-labs/l29b/task.md) | cluster | Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop. |
| [L30a](network-labs/l30a/task.md) | cluster | Edit shop/allow to permit only role=front in team-a to api on TCP 8080. Test team-a/good, team-a/bad and team-b/good. |
| [L30b](network-labs/l30b/task.md) | kind | Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it. |
| [L31a](network-labs/l31a/task.md) | kind | Adapted lab. The kind environment has no cloud load balancer. Preserve the existing LoadBalancer and demonstrate a working fallback by saving the NodePort response to ~/response. |
| [L31b](network-labs/l31b/task.md) | cluster | Adapted lab. Repair the Ingress shop/store for store.lab path /store (Prefix) to web:80. Preserve other.lab and restore the web Service selector. This is an object and backend exercise. No external ingress controller is assumed. |
| [L32a](network-labs/l32a/task.md) | kind | Recover the looping CoreDNS deployment. A working Corefile is available in ~/fault/Corefile. Restart CoreDNS after repair. |
| [L32b](network-labs/l32b/task.md) | cluster | Adapted lab. Offline bootstrap case. Inspect ~/bootstrap.txt. Correct ~/values.yaml for direct API access without reintroducing kube-proxy. Use unquoted keys. Do not replace the outer CNI. |
| [L33a](network-labs/l33a/task.md) | gateway | Repair only the parent section of cka-gw/shop to attach to edge/http. |
| [L33b](network-labs/l33b/task.md) | gateway | Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. |
| [L34a](gateway-labs/l34a/task.md) | gateway | Save the served gateway.networking.k8s.io resource names to ~/resources using kubectl api-resources -o name, and the cka-eg controllerName to ~/controller. |
| [L34b](gateway-labs/l34b/task.md) | gateway | Create GatewayClass cka-eg for the installed Envoy Gateway controller. Verify its current Accepted condition. |
| [L35a](gateway-labs/l35a/task.md) | gateway | Create cka-gw/edge using cka-eg with the requested listener. Verify Programmed. |
| [L35b](gateway-labs/l35b/task.md) | gateway | Create HTTPRoute shop in cka-gw attached to edge/http for app.example.com. Confirm web answers at /. |
| [L36a](gateway-labs/l36a/task.md) | gateway | Edit cka-gw/shop. Only exact /health goes to api. Keep the fallback to web. |
| [L36b](gateway-labs/l36b/task.md) | gateway | Edit cka-gw/shop. Route only X-Version: beta to canary. Keep web as fallback. |
| [L37a](gateway-labs/l37a/task.md) | gateway | Split cka-gw/shop between web and canary at 80/20 using backend weights. |
| [L37b](gateway-labs/l37b/task.md) | gateway | Repair the backend port of cka-gw/shop. Use Service api and keep targetPort 80. |
| [L38a](gateway-labs/l38a/task.md) | gateway | Create cka-gw/shop for /app on edge/http. Keep the old Ingress as migration input. Only Gateway traffic is graded. |
| [L38b](gateway-labs/l38b/task.md) | gateway | Demonstrate proxy access with the correct Host header. Save the successful body from / to ~/response. The local proxy Service can remain Pending externally. |
| [L39a](gateway-labs/l39a/task.md) | gateway | Repair only the parent section of cka-gw/shop to attach to edge/http. |
| [L39b](gateway-labs/l39b/task.md) | gateway | Create Secret edge-tls in cka-gw from ~/tls.crt and ~/tls.key. Add HTTPS listener secure on 443 for app.example.com and attach shop. Keep HTTP. |
| [L40a](gateway-labs/l40a/task.md) | gateway | Keep HTTPS routing to web. Add a separate route redirect on http for app.example.com, returning 301 to HTTPS with the original path. |
| [L40b](gateway-labs/l40b/task.md) | gateway | Change cka-gw/shop to rewrite prefix /app to / on web without a redirect. |
| [L41a](gateway-labs/l41a/task.md) | gateway | Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach. |
| [L41b](gateway-labs/l41b/task.md) | gateway | Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. |
| [L42a](gateway-labs/l42a/task.md) | gateway | Repair cka-gw/shop to reference web on its published port 80. Leave the existing Service intact. |
| [L42b](gateway-labs/l42b/task.md) | gateway | Repair cka-gw/web in place. Keep the existing route. Test a real response through the proxy. |
| [L43a](gateway-labs/l43a/task.md) | gateway | Demonstrate proxy access with the correct Host header. Save the successful body from / to ~/response. The local proxy Service can remain Pending externally. |
| [L43b](gateway-labs/l43b/task.md) | gateway | Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. |
| [L44a](gateway-labs/l44a/task.md) | gateway | Save the controller namespace and Deployment name separated by a space in ~/controller. Make no changes. |
| [L44b](gateway-labs/l44b/task.md) | gateway | Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. |
| [L45a](gateway-labs/l45a/task.md) | gateway | Create a new GatewayClass cka-eg for the installed controller. Preserve the unused wrong class. |
| [L45b](gateway-labs/l45b/task.md) | gateway | Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. |
| [L46a](gateway-labs/l46a/task.md) | gateway | Write only the Envoy Service name associated with cka-gw/edge to ~/frontend. Ignore the second Gateway in apps. |
| [L46b](gateway-labs/l46b/task.md) | gateway | Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down. |
| [L47a](gateway-labs/l47a/task.md) | gateway | Repair cka-gw/shop to reference web on its published port 80. Leave the existing Service intact. |
| [L47b](gateway-labs/l47b/task.md) | gateway | Demonstrate proxy access with the correct Host header. Save the successful body from / to ~/response. The local proxy Service can remain Pending externally. |
| [P3](course-p/p3/task.md) | cluster | In tools, restore scout revision 3 via Helm rollback. Preserve both Deployment UIDs and the untouched dev release. Check grades Helm history and the live template. Inspect Pod readiness separately. |
| [P11](course-p/p11/task.md) | cluster | Use ~/cka-mock/05. Update overlays/prod only. Keep the CPU request, generated MODE, four replicas and image. Render to /tmp/final.yaml. |
| [P19](course-p/p19/task.md) | cluster | Use ~/cka-mock/05. The blue version is already installed. The west overlay now contains green and an invalid selector change. Repair the overlay and apply it. Keep the existing Deployment and original Service selector. |
| [P20](course-p/p20/task.md) | cluster | The working release is already installed in flight. Use ~/cka-mock/release. Trigger the failed upgrade to 1.29 using bad. Keep the live Deployment on 1.28. Leave the failed revision for inspection. |
| [P21](course-p/p21/task.md) | cluster | Start with the failed upgrade already recorded. Use ~/cka-mock/release. Roll back pilot to 1 in flight, upgrade with agent and retain the Deployment UID, selector and two replicas. |
| [P22](course-p/p22/task.md) | cluster | Use ~/cka-mock/05. Repair overlays/miss. Preserve the existing ConfigMap reference, replicas and image. Save the corrected render in /tmp/after.yaml. |
| [P23](course-p/p23/task.md) | cluster | Use ~/cka-mock/05. Build vault for dev. Generate login from password with dummy content lab-only and no newline. Prefix names with demo- and retain the hash. Check renders the overlay without applying it. |
| [T1](course-t/t1/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T2](course-t/t2/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T3](course-t/t3/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T4](course-t/t4/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T5](course-t/t5/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T6](course-t/t6/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T7](course-t/t7/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T8](course-t/t8/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T9](course-t/t9/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T10](course-t/t10/task.md) | cluster | Inspect previous app logs for shop/checkout. Save those logs to ~/previous.log and fix the Deployment so both containers are Ready. Keep the app and sidecar names. Only the restart and log capture are graded. Use ~/previous.log for this variant. |
| [T11](course-t/t11/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T12](course-t/t12/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T13](course-t/t13/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T14](course-t/t14/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T15](course-t/t15/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T16](course-t/t16/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T17](course-t/t17/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T18](course-t/t18/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T19](course-t/t19/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T20](course-t/t20/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T21](course-t/t21/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T22](course-t/t22/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T23](course-t/t23/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T24](course-t/t24/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T25](course-t/t25/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T26](course-t/t26/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T27](course-t/t27/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [T28](course-t/t28/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [X1a](course-x/x1a/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [X1b](course-x/x1b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [X2a](course-x/x2a/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [X2b](course-x/x2b/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [m1](course-m/m1/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [m2](course-m/m2/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |
| [m10](course-m/m10/task.md) | gateway | Use GatewayClass public. Create shop/edge and shop/store with listener http on 80, host store.lab and PathPrefix /api to api:80. |
| [m11](course-m/m11/task.md) | gateway | Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged. |
| [m12](course-m/m12/task.md) | cluster | Use the machines and files in this session. Inspect the current state before making changes. |

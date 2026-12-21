"""Standalone lab variants. Numbered review sets retain the original written tasks."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
CASES={}
def add(ids,platform,task):
    for q in ids.split():
        assert q not in CASES
        CASES[q]=(platform,task)
K='kind'
S='cluster'
G='gateway'
def local(ids,task):add(ids,S,task)
def node(ids,task):add(ids,K,task)
def edge(ids,task):add(ids,G,task)
node('T1 T2 m1 B4 L9b','Restore API readiness on exam-control-plane. Inspect the static Pod and etcd listener. Keep the same data and original cluster identity. A known-good copy is in /root/api.original on the node.')
node('L9a','Restore API access to local etcd using the existing PKI. Compare the failing component with /root/api.original inside the node.')
node('T3 L8a','Restore the missing static Pod from /root/api.original inside exam-control-plane. Leave its data and keys intact.')
node('T8 L7a','Recover the worker exam-worker without resetting it. Confirm its lease advances and drill/waiting starts there.')
node('L7b m12','Restore kubelet connectivity to containerd on exam-worker. Preserve runtime state. Confirm a new Pod runs on the worker.')
node('L8b B6','Recover scheduling from the displaced manifest in /root on exam-control-plane. Allow drill/waiting to schedule normally.')
node('L24a','Install the supplied ~/fault/flannel.yaml and confirm Pod networking and DNS from drill/probe.')
local('B1','Use the controlplane terminal. Cilium handles Service routing. Keep kube-proxy absent and preserve the supplied settings.')
node('L30b B2','Restore the missing Flannel agent with ~/fault/flannel.yaml. Create another BusyBox Pod named fresh in drill and verify DNS from it.')
node('L5b B3','Restore the original lookup path. Verify the result from drill/probe.')
node('L32a J11','Restore the original lookup path without replacing the cluster. Verify a fresh lookup from the affected client.')
node('L24b J2','Recover CNI ADD on exam-worker. A misplaced plugin is under /root on that node. Recover drill/waiting without deleting the cluster.')
node('L28a J7 B5','Restore kube-proxy placement. Prove drill/probe can reach the new Service site on port 80. Leave the application intact.')
node('L2a L19b','exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration.')
node('L13a','Two nodes have pool=monitor. Make the agent DaemonSet cover both without changing either node. Retain its selector.')
node('L21b','Set fast as the only default StorageClass. Preserve slow and the original bound drill/history claim and volume.')
node('T4 m2 T23','Inside exam-control-plane, use the local etcd client and kubeadm PKI. Write the requested snapshot and a matching sha256sum file by appending .sha256 to its name. Keep both the API and etcd running.')
node('T5 T6 T12','The local member is exam-control-plane. Inspect the actual peer URL in its manifest. Restore /var/backups/cka/before.db inside that node to a NEW directory. Point the static Pod hostPath there. Retain /var/lib/etcd and recover shop/release color=blue. Use revision bump and mark-compacted for the Kubernetes watch cache.')
local('L1b','In shop, finish the web rollout with three updated replicas. Keep the three-slot quota. Allow zero surge and at most one unavailable.')
local('L2b','Remove only queue.example/approved on shop/job. Preserve queue.example/security and the Pod UID.')
local('L3a T10','Save that log to ~/previous.log. Restore both containers to Ready. Keep their names and images.')
local('L3b','Recover shop/web with nginx:1.27 without adding credentials.')
local('L4a L4b L27a L27b J1','Repair the original shop Service only. Use web for J1 and catalog otherwise. Preserve Service port 80. The client is tools/probe. For L27b use the backend’s current named port.')
local('L5a','In tools, fix Deployment probe-client HEALTH_URL to http://api.shop/ and confirm its logs show ok. Keep clients in their own namespaces.')
local('L6a L29a L29b J10 J15','Repair only policy in tools. Preserve isolation. Permit tools/probe (role=client) DNS on UDP/TCP 53 and HTTP to shop/api on TCP 8080. Deny direct HTTP to shop/private. Preserve the existing policies in shop.')
local('L30a','Edit shop/allow to permit only role=front in team-a to api on TCP 8080. Test team-a/good, team-a/bad and team-b/good.')
local('L10a','In shop replace the reports Pod using nodeSelector for the worker hostname. Keep PVC reports, its class and the mount at /reports. Use ~/reports.yaml as a starting point.')
local('L10b','Restore the missing config volume source in shop. Make the reports Pod read prod from /config/mode. Preserve the bound PVC and its mount.')
local('L11a','In shop repair the audit Role. Permit get on pods/log while retaining Pod read and denying Secret read. Keep the existing binding.')
local('L12a','Set a 50m CPU request on the proxy sidecar of shop/web. Preserve the app request and the CPU HPA. This exercise checks requests, even on a host without Metrics Server.')
local('L13b','Fix the init container of Deployment shop/init-shop to use the actual db Service port. The main container must start.')
local('L14a','In shop diagnose Deployment worker. Give it a 64Mi memory limit and keep the command, image and memory request unchanged. Verify a healthy replacement.')
local('L14b','Reconcile shop/web with its ConfigMap without hardcoding MODE. Verify prod inside the running Pod.')
local('L18a','Repair release cd in shop from ~/chart. Use the chart’s recognized key for three server replicas. Verify Helm state and Ready replicas.')
local('L18b','Render ~/chart as cd in shop to ~/render.yaml. Omit the CRD but retain the Deployment. Inspect both the crds directory and the chart values.')
local('L19a','In shop recover the unhealthy Deployment spare. Keep the three replicas across both workloads and the original PDB protecting app=web. A disruption must become possible. Do not drain the host.')
local('L20a','In shop make both containers in Deployment logs share the writer’s log. Retain their commands. Prove the reader now prints invoice.')
local('L20b','Make ~/rejected.yaml comply with restricted admission. Create shop/safe and keep the namespace policy. Use non-root UID 1000.')
local('L21a','Rebind Released Retain volume exam-reports to shop/reports. Preserve the PV identity and data. Do not mount the training volume.')
local('L23a','Fix ~/west so kubectl kustomize ~/west emits dev/west-web using nginx:1.29. Preserve ~/base.')

edge('L34a','Save the served gateway.networking.k8s.io resource names to ~/resources using kubectl api-resources -o name, and the cka-eg controllerName to ~/controller.')
edge('L34b','Create GatewayClass cka-eg for the installed Envoy Gateway controller. Verify its current Accepted condition.')
edge('L35a','Create cka-gw/edge using cka-eg with the requested listener. Verify Programmed.')
edge('L35b','Create HTTPRoute shop in cka-gw attached to edge/http for app.example.com. Confirm web answers at /.')
edge('L36a','Edit cka-gw/shop. Only exact /health goes to api. Keep the fallback to web.')
edge('L36b','Edit cka-gw/shop. Route only X-Version: beta to canary. Keep web as fallback.')
edge('L37a','Split cka-gw/shop between web and canary at 80/20 using backend weights.')
edge('L37b','Repair the backend port of cka-gw/shop. Use Service api and keep targetPort 80.')
edge('L38a','Create cka-gw/shop for /app on edge/http. Keep the old Ingress as migration input. Only Gateway traffic is graded.')
edge('L38b L43a L47b','Demonstrate proxy access with the correct Host header. Save the successful body from / to ~/response. The local proxy Service can remain Pending externally.')
edge('L39a L33a','Repair only the parent section of cka-gw/shop to attach to edge/http.')
edge('L39b','Create Secret edge-tls in cka-gw from ~/tls.crt and ~/tls.key. Add HTTPS listener secure on 443 for app.example.com and attach shop. Keep HTTP.')
edge('L40a','Keep HTTPS routing to web. Add a separate route redirect on http for app.example.com, returning 301 to HTTPS with the original path.')
edge('L40b','Change cka-gw/shop to rewrite prefix /app to / on web without a redirect.')
edge('L41a L16a','Set allowedRoutes on edge/http to select gateway-access=allowed. Label the route namespace accordingly. Only explicitly allowed namespaces should attach.')
edge('L41b L33b m11','Add a ReferenceGrant in the backend namespace. Authorize only the source namespace’s HTTPRoutes to access the single target Service. Keep route and parent unchanged.')
edge('L42a L47a','Repair cka-gw/shop to reference web on its published port 80. Leave the existing Service intact.')
edge('L42b','Repair cka-gw/web in place. Keep the existing route. Test a real response through the proxy.')
edge('L43b L44b L45b L46b','Restore the original Envoy Gateway controller to one replica. Verify current-generation conditions and traffic on the new route. This lab reproduces a stalled controller by scaling it down.')
edge('L44a','Save the controller namespace and Deployment name separated by a space in ~/controller. Make no changes.')
edge('L45a','Create a new GatewayClass cka-eg for the installed controller. Preserve the unused wrong class.')
edge('L46a','Write only the Envoy Service name associated with cka-gw/edge to ~/frontend. Ignore the second Gateway in apps.')
edge('L16b','Repair the hostname of shop/orders so it matches listener secure on edge/edge. Confirm HTTPS using the supplied certificate.')
edge('L15b','Repair the certificate reference on the second HTTPS listener secure for store.lab. Use the supplied shop-tls Secret and preserve app.example.com.')
edge('m10','Use GatewayClass public. Create shop/edge and shop/store with listener http on 80, host store.lab and PathPrefix /api to api:80.')
local('T25 T11','Native two-node Killercoda incident. Work as root on controlplane. Recover local etcd and full API readiness. Inspect /root/cka-recovery for displaced files. Preserve the original data, certificates and cka-proof/original. The API may stop answering even /version during a prolonged outage.')
def enrich(bank):
    for q,ns in {'P2':'ops','m4':'ops','P4':'prod','P5':'prod','m5':'prod','P17':'dev','P18':'dev'}.items():
        bank[q]['spaces']=[ns]
    for q in ('P2','m4'):
        bank[q]['note']='Use the supplied ~/cka-mock/argo-cd-10.20.12.tgz in place of the repository reference. Check compares the complete resource inventory and the release list in ops. Do not install anything.'
    bank['P17']['note']='Work from ~/cka-mock/05. Build west with COLOR=blue, envFrom and a replacement from the Service name to HOST. Check the complete render. The full overlay is in the solution.'
    bank['P6']['prompt']='Install the Book operator from the local files on controlplane. Establish the namespaced books.lab.example CRD, deploy the controller, then create the atlas Book in shop.'
    for q,(mode,task) in CASES.items():
        item=bank[q]
        item['mode']=mode
        item['title']=item['title'].split('  /  ')[0]
        item['note']=task
        if q in NATIVE:
            # Keep paper IPs, alternate hostnames and synthetic symptoms out of the live instructions.
            item['prompt']=task
            item['note']='Use the machines and files in this session. Inspect the current state before making changes.'
        if q in ('J11','L32a','L5b'):
            item['prompt']='From drill/probe, restore access by name to kubernetes.default.svc.cluster.local. Keep the original client and Service. Investigate before making changes.'
        if mode==K:
            item['note']+=' Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.'
        if mode==G:
            item['note']+=' Envoy Gateway is installed. Run `cat ~/gateway.txt` for the exact names, host and port. Allow time for proxy reconciliation.'
        if q in ('L4a','L4b','L27a','L27b','J1'):
            item['note']='Repair the existing Service '+('web' if q=='J1' else 'catalog')+' in shop. Preserve port 80. Test from tools/probe.'+(' Keep a named target port.' if q=='L27b' else '')
        if q=='L2b':item['note']+=' The remaining gate deliberately keeps this Pod unscheduled.'
        if mode==K and q in ('L7b','m12'):item['note']+=' This variant stops containerd. Inspect service enablement before modifying any endpoint.'
        if mode==K and q in ('L11b','L9b','L7a'):item['note']+=' The injected condition uses a local configuration or service failure. Trust the live evidence over the paper symptom.'
        if q in ('T10','L3a'):
            item['prompt']='In shop the app container of Deployment checkout restarts after a command edit. Capture its previous log before replacing the Pod.'
        if q=='P20':item['prompt']='In ~/cka-mock/release, agent is the working chart. The bad copy changes both the selector and the template label to app=changed.'
        if q=='P22':item['prompt']=item['prompt'].replace('kustomize/overlays/miss','~/cka-mock/05/overlays/miss')
        if q in ('L6b','L32b','L15a','L31b','L26a','J28','L1a','L12b','L22a','L18b','L23a','L31a'):item['note']='Adapted lab. '+item['note']

node('L11b','The worker has a bad kubelet client configuration. Restore the original kubelet.conf from /root on exam-worker. Keep the existing node identity and verify the worker lease.')
node('L25b L26b J3','Inside exam-control-plane repair the accidental route to the worker backend Pod. Leave Flannel and both original Pods intact. Test from drill/local to the worker Pod IP on 80.')
node('L26a J28','Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN.')
node('L28b J9','In drill, make the original NodePort 30080 serve through either node. Keep one backend on the worker. Test the control-plane node address from the Ubuntu host.')
node('L31a','The kind environment has no cloud load balancer. Preserve the existing LoadBalancer and demonstrate a working fallback by saving the NodePort response to ~/response.')
node('L25a','On exam-worker the host-local allocation range is artificially restricted. Repair /etc/cni/net.d/10-flannel.conflist using the original under /root and get drill/waiting online. Never clear existing leases.')
local('L1a','This cluster uses a 2100m namespace CPU quota to model the worker budget. Reduce each of three shop/web requests to the largest equal number of millicores that fits. Keep the quota. Actual scheduling depends on the worker CPU.')
local('L12b','Correct ~/queue.yaml to pass server dry-run using an External metric called queue_depth. Use minimum 1 on hosts without HPAScaleToZero. No external adapter is installed.')
local('L17a','Repair ~/widget.yaml using discovery and create shop/blue. Keep the installed CRD.')
local('L15a L31b','Repair the Ingress shop/store for store.lab path /store (Prefix) to web:80. Preserve other.lab and restore the web Service selector. This is an object and backend exercise. No external ingress controller is assumed.')
local('L22a','Use the training CA in ~/pki to issue server.crt for 10.0.0.12 with the existing server.key. Do not modify cluster PKI.')

local('L17b','cert-manager is installed. Diagnose Certificate shop/site. Correct its issuerRef to the existing self-signed Issuer and verify Secret site-tls.')
local('L6b','Offline Calico configuration case. Inspect ~/events.txt then fix node selection in ~/calico-node.yaml so the DaemonSet covers the listed worker. Validate locally. Do not install Calico.')
local('L32b','Offline bootstrap case. Inspect ~/bootstrap.txt. Correct ~/values.yaml for direct API access without reintroducing kube-proxy. Use unquoted keys. Do not replace the outer CNI.')


local('P3','In tools, restore scout revision 3 via Helm rollback. Preserve both Deployment UIDs and the untouched dev release. Check grades Helm history and the live template. Inspect Pod readiness separately.')
local('P20','The working release is already installed in flight. Use ~/cka-mock/release. Trigger the failed upgrade to 1.29 using bad. Keep the live Deployment on 1.28. Leave the failed revision for inspection.')
local('P21','Start with the failed upgrade already recorded. Use ~/cka-mock/release. Roll back pilot to 1 in flight, upgrade with agent and retain the Deployment UID, selector and two replicas.')
local('P11','Use ~/cka-mock/05. Update overlays/prod only. Keep the CPU request, generated MODE, four replicas and image. Render to /tmp/final.yaml.')
local('P19','Use ~/cka-mock/05. The blue version is already installed. The west overlay now contains green and an invalid selector change. Repair the overlay and apply it. Keep the existing Deployment and original Service selector.')
local('P22','Use ~/cka-mock/05. Repair overlays/miss. Preserve the existing ConfigMap reference, replicas and image. Save the corrected render in /tmp/after.yaml.')
local('P23','Use ~/cka-mock/05. Build vault for dev. Generate login from password with dummy content lab-only and no newline. Prefix names with demo- and retain the hash. Check renders the overlay without applying it.')

# Native recovery runs after the original written sets have been generated.
NATIVE=json.loads((HERE/'recovery.json').read_text())
for _q,_task in NATIVE.items():
    CASES[_q]=(S,'Native two-node lab. '+_task)

local('P6', 'Use the supplied /opt/books/crds.yaml, /opt/books/controller Helm chart and /opt/books/sample.yaml. The tools and shop namespaces already exist. Install the release as librarian in tools. Leave the sample at one replica and verify the Book owns the ready shop/atlas Deployment.')

# Short answer key

Use the exact values shown, separated by spaces. These are checkpoints. Consult the named PDF lesson for the complete solution.

## A1 · Read the certificate chain
OpenSSL extension name to check for the new IP
`subjectAltName`

## A2 · Renew or recover a missing leaf
kubeadm certs subcommand for an expired intact pair, then init phase group for a missing pair
`renew certs`

## A3 · Request a user certificate
Kubernetes signer for a normal API client, then requested lifetime in seconds
`kubernetes.io/kube-apiserver-client 86400`

## A5 · Prepare Linux and the runtime
IPv4 forwarding sysctl and containerd cgroup option for systemd
`net.ipv4.ip_forward SystemdCgroup`

## A6 · Bootstrap and join with kubeadm
Name the two long kubeadm init flags for the stable address and Pod network
`--control-plane-endpoint --pod-network-cidr`

## A7 · Add a highly available control plane
Voters needed for quorum, then simultaneous voter failures tolerated after both joins
`2 1`

## A8 · Upgrade without skipping a minor
Give the kubeadm upgrade subcommands for first control plane and worker, in order
`apply node`

## A9 · Log in with the certificate you issued
Two kubectl words that reveal the authenticated identity
`auth whoami`

## A10 · Where kubeadm configuration comes from
Namespace, ConfigMap name and data key for kubeadm cluster settings
`kube-system kubeadm-config ClusterConfiguration`

## A11 · Reconstruct a reviewed kubeadm file
Two kubeadm configuration kinds in file order, node first
`InitConfiguration ClusterConfiguration`

## A12 · Choose the narrowest kubeadm phase
After kubeadm init phase, which two words regenerate only the controller manager?
`control-plane controller-manager`

## A13 · Back up the host and its trust chain
Default kubeadm directory containing local signing keys and certificates
`/etc/kubernetes/pki`

## A14 · Build a disposable CA and client
OpenSSL verify purpose for client authentication and flag for the issuer file
`sslclient -CAfile`

## A15 · Repair discovery after partial bootstrap
Namespace and ConfigMap required for public bootstrap discovery
`kube-public cluster-info`

## A16 · Resume init from a known checkpoint
Endpoint for API readiness, then the ConfigMap confirming cluster config upload
`/readyz kubeadm-config`

## A17 · Find the file a component actually reads
Static manifest filename and default client filename for the scheduler
`kube-scheduler.yaml scheduler.conf`

## A18 · Recover a usable kubeadm configuration
Key inside data to extract, followed by the node-specific kubeadm kind to add
`ClusterConfiguration InitConfiguration`

## A19 · Reconstruct settings when the API is down
Name the API server flags for the Service CIDR and datastore endpoints
`--service-cluster-ip-range --etcd-servers`

## A20 · Resume bootstrap through the first API response
After kubeadm init phase, name the phase that waits for the control plane
`wait-control-plane`

## A21 · Replace one missing component identity
Two arguments after kubeadm init phase for just the missing client
`kubeconfig scheduler`

## A22 · The API works but the node is missing
Node condition and kubelet service to check before marking the node
`Ready kubelet`

## A23 · Finish configuration, discovery and add-ons
Phase for bootstrap discovery tokens and phase group for DNS and proxy
`bootstrap-token addon`

## A24 · Recovery when the original trust is lost
Can the snapshot alone recover the original CA private key? Give yes/no and the standard key filename
`no ca.key`

## A25 · Choose the command for a missing phase
Two arguments after kubeadm init phase to rebuild only the API manifest
`control-plane apiserver`

## A26 · From CSR approval to a working client
Status field containing an issued CSR certificate, using dot notation
`status.certificate`

## A27 · A join reaches an obsolete API endpoint
Discovery ConfigMap followed by its kubeconfig data key
`cluster-info kubeconfig`

## A28 · A worker failed halfway through joining
Which Node identity field distinguishes replacement objects with the same name? Use dot notation
`metadata.uid`

## D1 · Choose the right placement rule
One Pod spec key for exact node labels, two affinity subkeys, then the spread key
`nodeSelector podAffinity podAntiAffinity topologySpreadConstraints`

## D4 · Preferred affinity and operators
Name the required node label for Linux and the preferred node affinity field
`kubernetes.io/os preferredDuringSchedulingIgnoredDuringExecution`

## D8 · Taints, tolerations and dedicated nodes
Give the taint and the additional Pod field for selecting a dedicated node by exact labels
`dedicated=batch:NoSchedule nodeSelector`

## D9 · Topology spread and skew arithmetic
Under strict skew one, which zone can accept the next Pod? Give zone and final counts after five, east first
`west 3 2`

## D11 · Debug a Pod that cannot fit
Can the scheduler pool memory from different nodes? Give yes/no then the Pod resources field used for fit
`no requests`

## D13 · Why replica three stays Pending
Which node and label assignment correct the stale hardware inventory?
`three disk=ssd`

## D14 · The matching host is tainted
Give the one taint to tolerate and the precise toleration operator
`team=etl:NoSchedule Equal`

## D15 · The other Pod can block placement
Name the resident Pod, its namespace and a permitted hostname for the report when the guard is on one and the other host is two
`guard pins two`

## D16 · Two nodes can still mean one domain
Give the global minimum with only one eligible zone and the newly approved node name
`0 three`

## D17 · The tainted zone still counts
Give the topology spread field and value that exclude untolerated taints
`nodeTaintsPolicy Honor`

## F4 · Extract exact answers without a header
Give the exact CRD spec field used for equality filtering and the requested group
`spec.group cert-manager.io`

## F6 · Six shortcuts worth rehearsing
Non-preempting policy value, priority and five-field hourly cron expression
`Never 8999 0 * * * *`

## F7 · Type less without hiding the command
Two field selector terms in order, node then phase, separated by a comma
`spec.nodeName=w2,status.phase=Running`

## F8 · Change one field and preserve the rest
Which metadata list links the child to its controller, then which kubectl two-word operation changes an image by container name?
`ownerReferences set image`

## F9 · A second two-hour rehearsal
Name the first drill, final drill and minutes reserved for review in the main circuit
`F4 T12 10`

## F10 · Draft five resources under time pressure
Give the five Kubernetes kinds in the order requested, using full names
`Service HorizontalPodAutoscaler ConfigMap Job Pod`

## G1 · Three backends you can tell apart
Three response body markers to distinguish backends, in prompt order
`web api canary`

## G2 · A complete HTTP routing baseline
Listener protocol and route kind
`HTTP HTTPRoute`

## G3 · Test the proxy without a public IP
Which kubectl operation can reach a proxy Service through the API? Give the verb only
`port-forward`

## G4 · Design matches before assigning weights
Path match type for /health only, then the field for proportional backend distribution
`Exact weight`

## G5 · Move TLS termination to the listener
TLS listener mode and secret reference array key
`Terminate certificateRefs`

## G6 · Redirects and rewrites in working YAML
Filter types for client-visible redirection and upstream-only rewriting, in order
`RequestRedirect URLRewrite`

## G7 · Authorize a shared Gateway narrowly
Name the listener field enabling cross-namespace routes and the kind authorizing backend access
`allowedRoutes ReferenceGrant`

## G8 · Read a controller observation in context
Accepted=True and ResolvedRefs=False with BackendNotFound for web. Which backend kind and name should be checked?
`Service web`

## J1 · Network triage on one sheet
Backend listens on 8080. Give the two numeric ports to test, direct Pod then Service
`8080 80`

## J2 · A Pod has no IP address
Which interface handles sandbox network setup, and which runtime handles it on a containerd worker?
`CNI containerd`

## J3 · Flannel fails between nodes
Which interface parameter should you compare if only large transfers stall?
`MTU`

## J4 · IP allocation or a broken route?
Address allocator acronym, then Linux command to list IPv4 routes
`IPAM ip route`

## J5 · Flannel and NetworkPolicy enforcement
Does standalone Flannel enforce standard NetworkPolicy? Reply yes or no
`no`

## J7 · One node lost Service forwarding
In a conventional kubeadm cluster which node agent installs Service forwarding rules?
`kube-proxy`

## J8 · No kube-proxy DaemonSet
With Cilium proxy replacement, which DaemonSet should you inspect instead?
`cilium`

## J9 · NodePort works on one address only
Which Service field may restrict external traffic to local endpoints, and which value does so?
`externalTrafficPolicy Local`

## J10 · A DNS timeout after isolation
Give the two transports to allow for DNS and the port, datagrams first
`UDP TCP 53`

## J11 · CoreDNS is stuck in a forwarding loop
CoreDNS plugin detecting recursive forwarding and stanza that selects the upstream
`loop forward`

## J12 · SERVFAIL, NXDOMAIN or an empty answer?
What DNS code indicates a nonexistent name? Which code indicates a server failure?
`NXDOMAIN SERVFAIL`

## J14 · Read the results of a policy test
The only allow selects good. Give expected results for good then bad using allow or deny
`allow deny`

## J15 · Run the incident from start to finish
Give the port to check at the backend, and both policy directions, caller first
`8080 egress ingress`

## J26 · Read a Corefile without replacing it
Corefile plugin for internal discovery followed by the upstream forwarding plugin
`kubernetes forward`

## J27 · Find the active Service implementation
Which kube-system DaemonSet should be checked first in standard kubeadm, then which common eBPF replacement?
`kube-proxy cilium`

## J28 · A small response works, a large one stalls
Assuming 50 bytes VXLAN overhead, give the inner MTU then IPv4 ICMP payload size for a full-size probe
`1450 1422`

## J29 · DNS works on one node only
The file listing resolvers in a Pod and the conventional DNS Service in kube-system
`/etc/resolv.conf kube-dns`

## J30 · Why an existing Service returns NXDOMAIN
CoreDNS kubernetes plugin option returning NXDOMAIN for Services with no ready endpoints
`ignore empty_service`

## J31 · Read the port and target in an SRV record
Named port is http over TCP. Give the owner name for the peers SRV query in catalog, cluster domain cluster.local
`_http._tcp.peers.catalog.svc.cluster.local`

## K9 · Reset the right lab and retry
Safest way to obtain a pristine attempt, reuse or fresh?
`fresh`

## K13 · Publish the automatic scenarios
Which field of a scenario step names the script that drives the Check button?
`verify`

## L1a · Why the new replicas cannot fit
Give remaining CPU and the equal per-replica maximum in millicores with units
`2100m 700m`

## L1b · Why the new replicas cannot fit
Give integer maxSurge then maxUnavailable
`0 1`

## L2a · Scheduling filters and deliberate holds
Give the matching taint string and exact toleration operator
`dedicated=batch:NoSchedule Equal`

## L2b · Scheduling filters and deliberate holds
Name the Pod spec array that must keep the other gate
`schedulingGates`

## L3a · A failed start and a failed pull
Flag to read the preceding container instance
`--previous`

## L3b · A failed start and a failed pull
Which Pod section records registry pull failures before logs exist?
`Events`

## L4a · First fix selection, then the socket
Give the required selector in key=value form
`app=catalog`

## L4b · First fix selection, then the socket
Give the Service field and numeric target
`targetPort 8080`

## L5a · Namespace failure or DNS outage
Shortest namespace-qualified DNS name for this caller
`api.shop`

## L5b · Namespace failure or DNS outage
Which Deployment and namespace normally supply those ready DNS endpoints?
`coredns kube-system`

## L6a · Two ways to lose policy connectivity
Name the missing direction and the side on which it applies, client or server
`egress client`

## L6b · Two ways to lose policy connectivity
Name the standard Calico node DaemonSet and IP allocation subsystem acronym
`calico-node IPAM`

## L7a · Read the host before changing the node
Give the systemd service and the Lease spec field used to confirm recovery
`kubelet renewTime`

## L7b · Read the host before changing the node
Give the crictl flag for choosing a socket and command for reporting runtime information
`--runtime-endpoint info`

## L8a · Static files and a silent scheduler
Name the kubelet configuration field governing the watched directory
`staticPodPath`

## L8b · Static files and a silent scheduler
Give the component to inspect and its default static manifest filename
`kube-scheduler kube-scheduler.yaml`

## L9a · The API points at the wrong database
Give the API server flags for etcd CA and client certificate, in order
`--etcd-cafile --etcd-certfile`

## L9b · The API points at the wrong database
Name the API server argument that controls the datastore URLs
`--etcd-servers`

## L10a · Binding failure or mount failure
Give the bypassing field then the exact-match scheduling alternative
`nodeName nodeSelector`

## L10b · Binding failure or mount failure
After binding, which node agent coordinates mounting through the storage interface? Give agent and interface acronym
`kubelet CSI`

## L11a · Access denied and kubelet identity
Give the RBAC subresource and required read verb
`pods/log get`

## L11b · Access denied and kubelet identity
Give the current kubelet client PEM symlink basename
`kubelet-client-current.pem`

## L12a · Unknown targets and an idle queue
Give the sidecar resources subfield required for utilization, in dot notation from requests
`requests.cpu`

## L12b · Unknown targets and an idle queue
Two metric types permitting scale to zero with the feature enabled, alphabetical order
`External Object`

## L13a · Missing agents and stalled initialization
Give the DaemonSet status field for desired coverage
`desiredNumberScheduled`

## L13b · Missing agents and stalled initialization
Give the two-word kubectl operation for reading the initializer output
`kubectl logs`

## L14a · Stale values after a rollout
Name the container termination reason for an OOM then the Pod-level eviction reason
`OOMKilled Evicted`

## L14b · Stale values after a rollout
Which two-word kubectl operation refreshes env-based configuration in Deployment Pods?
`rollout restart`

## L15a · Find the failing virtual host
Which HTTP header and URL component identify the virtual route?
`Host path`

## L15b · Find the failing virtual host
Name the TLS handshake extension acronym selecting the host, then certificate name extension acronym
`SNI SAN`

## L16a · Two independent attachment checks
Which listener field governs permission to attach from shop?
`allowedRoutes`

## L16b · Two independent attachment checks
Give the required sectionName and matching hostname
`secure store.lab`

## L17a · Discovery and reconciliation fail differently
Which boolean in each CRD version determines whether clients can call it?
`served`

## L17b · Discovery and reconciliation fail differently
Which cert-manager resource kind normally follows a Certificate when issuance starts?
`CertificateRequest`

## L18a · Argo CD packaging decisions
Which three-word Helm command shows the deployed manifests?
`helm get manifest`

## L18b · Argo CD packaging decisions
Give the Argo CD value to prevent installing templated CRDs
`crds.install=false`

## L19a · Drain blocked and high priority waiting
How many disruptions are allowed and how many Ready replicas allow one eviction?
`0 3`

## L19b · Drain blocked and high priority waiting
Which Pod array permits matching taints? Does priority replace it? Give the field then yes/no
`tolerations no`

## L20a · Sidecar paths and admission rules
Name the shared ephemeral volume type and the container field mapping paths
`emptyDir volumeMounts`

## L20b · Sidecar paths and admission rules
Give runAsNonRoot, the capabilities drop entry and the runtime default seccomp type
`true ALL RuntimeDefault`

## L21a · Keep the correct disk and class
Name the stale PV spec reference field and identity key within it
`claimRef uid`

## L21b · Keep the correct disk and class
Which StorageClass annotation controls default selection?
`storageclass.kubernetes.io/is-default-class`

## L22a · A certificate for the former address
Give the missing IP and the kubeadm apiServer field for extra SANs
`10.0.0.12 certSANs`

## L23a · The base image survives an overlay
Give the desired namePrefix, namespace and newTag
`west- dev 1.29`

## L24a · No network after bootstrap
Which standard directory should be checked for primary network configuration before installing another plugin?
`/etc/cni/net.d`

## L24b · No network after bootstrap
Give the missing plugin binary path in the standard CNI directory
`/opt/cni/bin/bridge`

## L25a · IP pools and remote Pod paths
Give the allocation subsystem acronym and Node spec field containing one assigned network range
`IPAM podCIDR`

## L25b · IP pools and remote Pod paths
Give the Linux command prefix for looking up the remote Pod IP route
`ip route get`

## L26a · A broken tunnel or an overlapping subnet
Interface property and IPv4 ping flag pair for prohibiting fragmentation
`MTU -M do`

## L26b · A broken tunnel or an overlapping subnet
Which three command words reveal the winning route to the Pod?
`ip route get`

## L27a · Which Service field changed?
Give the updated selector key=value
`track=stable`

## L27b · Which Service field changed?
Give the Service field and corrected named target
`targetPort web`

## L28a · ClusterIP and NodePort fail separately
Which agent should be checked on a kube-proxy-based node, and which node?
`kube-proxy w2`

## L28b · ClusterIP and NodePort fail separately
Give the Service spec field governing node-local external traffic
`externalTrafficPolicy`

## L29a · A blocked request and a blocked lookup
Give the two policy directions in connection order, then the server port
`egress ingress 8080`

## L29b · A blocked request and a blocked lookup
Give protocol names and destination port needed for normal DNS, UDP first
`UDP TCP 53`

## L30a · Policy scope and leftover Flannel state
How many peer list entries should contain both the namespace and Pod selectors?
`1`

## L30b · Policy scope and leftover Flannel state
Give the standard path containing old CNI config and the previous plugin name
`/etc/cni/net.d flannel`

## L31a · No outside address and an HTTP error
Which Service status path would contain a provisioned address? Start at status
`status.loadBalancer.ingress`

## L31b · No outside address and an HTTP error
Which status suggests route mismatch then which suggests upstream unavailability?
`404 503`

## L32a · Name resolution and proxy bootstrap
Give the previous-log flag and plugin detecting recursion
`--previous loop`

## L32b · Name resolution and proxy bootstrap
Which two Cilium Helm keys select a direct API endpoint, host first?
`k8sServiceHost k8sServicePort`

## L33a · The listener and its backend disagree
Name the parent reference field selecting a listener and listener field authorizing namespaces
`sectionName allowedRoutes`

## L33b · The listener and its backend disagree
Which permission object and target namespace are needed?
`ReferenceGrant data`

## L34a · Find the implementation and register its class
Which kubectl command word lists API resources and which kind records the controller name?
`api-resources GatewayClass`

## L34b · Find the implementation and register its class
Give the default Envoy Gateway controllerName for the new class
`gateway.envoyproxy.io/gatewayclass-controller`

## L35a · Create the listener and attach the route
Give listener name, protocol, port and hostname
`http HTTP 80 app.example.com`

## L35b · Create the listener and attach the route
Give route kind, backend name and Service port
`HTTPRoute web 80`

## L36a · An exact path and a beta header
Give the path match type for the health rule and fallback match type for slash
`Exact PathPrefix`

## L36b · An exact path and a beta header
Give the HTTPRoute match list key, header name and value
`headers X-Version beta`

## L37a · Canary weights and the Service port
Give minimum integer weights for web then canary
`4 1`

## L37b · Canary weights and the Service port
Give the correct backend reference port
`8081`

## L38a · Migrate one path without losing the host
Give the replacement route kind and the original path
`HTTPRoute /app`

## L38b · Migrate one path without losing the host
Give the missing HTTP header name and its baseline host
`Host app.example.com`

## L39a · Repair the parent and terminate TLS
Give the parent field and corrected listener
`sectionName http`

## L39b · Repair the parent and terminate TLS
Give listener TLS mode and certificate Secret name
`Terminate edge-tls`

## L40a · Redirect the client or rewrite upstream
Give filter type and HTTP permanent redirect status supported by the v1 baseline
`RequestRedirect 301`

## L40b · Redirect the client or rewrite upstream
Give filter type and prefix replacement type
`URLRewrite ReplacePrefixMatch`

## L41a · Two different namespace permissions
Give the allowedRoutes namespaces.from value and label in key=value form
`Selector gateway-access=allowed`

## L41b · Two different namespace permissions
Give the authorization kind, target namespace and source namespace
`ReferenceGrant cka-gw apps`

## L42a · Missing references and empty backends
Give the corrected backend name
`web`

## L42b · Missing references and empty backends
The backend Pods have app=web. Give the repaired selector in key=value form
`app=web`

## L43a · Pending address or absent controller
Give the kubectl subcommand for a temporary local tunnel
`port-forward`

## L43b · Pending address or absent controller
Give the kubectl operation and the minimal positive target replica count
`scale 1`

## L44a · Find the controller outside kube-system
Give the short kubectl flag for listing objects across all namespaces
`-A`

## L44b · Find the controller outside kube-system
Which GatewayClass spec field must match the running implementation?
`controllerName`

## L45a · Wrong identity and stale observations
Give the standard Envoy Gateway controllerName for the replacement
`gateway.envoyproxy.io/gatewayclass-controller`

## L45b · Wrong identity and stale observations
Can this True condition be trusted? Give yes/no and the generation it must report
`no 5`

## L46a · Find the proxy that serves this Gateway
Give the owning Gateway namespace and name in that order
`cka-gw edge`

## L46b · Find the proxy that serves this Gateway
Which component reconciles new routes, controller or proxy?
`controller`

## L47a · Distinguish two port failures
Give the correct numeric route backend port
`80`

## L47b · Distinguish two port failures
Which path remains unverified, internal or external?
`external`

## N1 · Trace a request across nodes
After testing a local Pod, which numeric address avoids DNS and Service translation on the remote worker? Use PodIP or ClusterIP
`PodIP`

## N4 · Diagnose CoreDNS by scope
Shortest namespace-qualified name that works from tools with the standard search path
`api.shop`

## N8 · Build a Gateway and attach a route
Gateway class, HTTPRoute hostname and Service port
`public store.lab 80`

## N9 · Resolve cross-namespace references
Give the namespace that controls attachment, then the namespace hosting the required ReferenceGrant
`edge data`

## N10 · Migrate HTTPS without losing the host
TLS termination mode and Gateway API redirect filter
`Terminate RequestRedirect`

## N11 · Debug a Gateway from its status
Which HTTP request header selects the virtual host and which route field lists names?
`Host hostnames`

## N12 · Choose addresses and ports by caller
Which proposed CIDR is inside the host network?
`10.0.16.0/20`

## N13 · Render a CNI before installing it
Give the kubeProxyReplacement value and the per-node numeric IPv4 prefix length
`false 24`

## N14 · Read EndpointSlices and proxy behavior
Give the externalTrafficPolicy value that excludes remote endpoints
`Local`

## N15 · Send canary traffic by header and weight
Give stable and canary weights for non-preview requests, reduced to the smallest integers
`9 1`

## N16 · Route one gRPC method
Route kind and exact fully qualified service and method as two separate words after the kind
`GRPCRoute inventory.Stock Reserve`

## N17 · Install a Gateway controller in a lab
Full controllerName for the default Envoy Gateway controller
`gateway.envoyproxy.io/gatewayclass-controller`

## N18 · Map the address before testing it
Give the Pod address, then the virtual Service address
`10.244.2.8 10.96.12.30`

## N19 · Read ports as paths between peers
For standard Flannel VXLAN on Linux give transport and default destination port
`UDP 8472`

## N20 · Choose one CNI installation path
How many independent primary Pod networks should be installed in this exercise? Give a digit
`1`

## N21 · Cilium before the first Service works
Cilium Helm settings for the direct API host and port, key=value form, host first
`k8sServiceHost=10.0.0.11 k8sServicePort=6443`

## N22 · Replace a CNI without guessing what survived
Which standard node directory contains the old CNI configuration files?
`/etc/cni/net.d`

## N24 · Select the right exposure mechanism
Service type for a DNS alias, clusterIP value for direct endpoint discovery, then managed external Service type
`ExternalName None LoadBalancer`

## N26 · Install an Ingress controller deliberately
Should the class be default? Give true or false followed by the Ingress spec field selecting a class
`false ingressClassName`

## P3 · Repair a failed Helm revision
Give the shortest Helm rollback command with release, revision and namespace flag in that order
`helm rollback scout 3 -n tools`

## P6 · Install an operator and prove it works
Condition required for a CRD to finish registration, then the controller workload kind used by this lab
`Established Deployment`

## P7 · Identify the failing extension
Give the interface acronyms in the order of the three failures
`CRI CNI CSI`

## P9 · Install cert-manager from a pinned chart
Give the cert-manager values override to enable CRD installation
`crds.enabled=true`

## P10 · Prove an operator created a Secret
Two namespaced kinds to create in order, followed by the resulting credential kind
`Issuer Certificate Secret`

## P11 · Patch by name or by position
Which merge key identifies the right container independently of its index? Give key and value
`name nginx`

## P12 · Install a node component with Kustomize
Which kubectl apply flag reads a Kustomization directory? Give its short form
`-k`

## P14 · Check Helm syntax in twenty seconds
Give the short Helm flag for searching all namespaces and the command word used for revision records
`-A history`

## P19 · A harmless label breaks an upgrade
Which field makes the existing Deployment reject a new selector? Give its path beginning with spec
`spec.selector`

## P20 · The failed release contains the right image
Which Deployment field cannot be changed by the broken upgrade? Give its path beginning with spec
`spec.selector`

## P21 · Rollback creates another revision
After revisions 1 and 2, which numbers are assigned to the successful rollback and subsequent successful upgrade?
`3 4`

## P22 · A patch succeeds without matching anything
Name of the container to match, CPU request and final memory limit
`nginx 200m 256Mi`

## P23 · Generate a Secret and update the right Pod
Kustomize generator key followed by the Pod key for referencing one generated Secret key
`secretGenerator secretKeyRef`

## S1 · Choose a default StorageClass
Binding mode, expansion boolean and reclaim policy for fast
`WaitForFirstConsumer true Retain`

## S2 · Bind an existing volume and mount it
Which PVC spec key explicitly selects the PV and what is its value here?
`volumeName archive`

## S4 · Expand a claim and diagnose Pending
Target capacity and binding mode requiring a scheduled consumer
`8Gi WaitForFirstConsumer`

## S5 · Build a local PV with node affinity
Local PV path, mandatory topology field under spec and required reclaim policy
`/mnt/archive nodeAffinity Retain`

## S7 · Access modes, reclaim policy and data
Access mode abbreviations for many readers, one node with writers and a single writer Pod
`ROX RWO RWOP`

## S8 · A Bound claim still shows FailedBinding
The new UID matches both sides and both objects are Bound. Patch again? Give yes/no then the PV spec field holding the UID in dot notation
`no claimRef.uid`

## S9 · A free local volume on the wrong node
The volume is on host two. Give its binding mode and eligible hostname
`WaitForFirstConsumer two`

## T1 · When kubectl stops working
Local runtime CLI for failed API containers, then API readiness endpoint
`crictl /readyz`

## T2 · Repair a crashing API server
Confirmed client listener is 2379. Give the corrected complete API server flag
`--etcd-servers=https://127.0.0.1:2379`

## T3 · A static Pod never starts
Kubelet config field controlling its watched static manifest directory
`staticPodPath`

## T4 · Make a verifiable etcd backup
Give the two three-word commands for online capture and offline status in etcd 3.6
`etcdctl snapshot save etcdutl snapshot status`

## T5 · Restore into a fresh directory
Give the etcdutl restore flags that advance revision and invalidate stale watches
`--bump-revision --mark-compacted`

## T6 · Switch storage and prove recovery
Which volume field points to the restored directory on the host? Use dot notation starting with hostPath
`hostPath.path`

## T7 · What a successful restore looks like
Choose the stronger proof of restored state, endpoint health or a pre-snapshot marker. Reply health or marker
`marker`

## T8 · Isolate a NotReady worker
Namespace of the node heartbeat and advancing field within Lease spec
`kube-node-lease renewTime`

## T9 · Separate scheduler and controller faults
Component to inspect for absent ReplicaSets, then for unassigned Pods with no scheduler events
`kube-controller-manager kube-scheduler`

## T10 · Read the last failure and measure load
Log flag for a prior instance, then sort flag for busiest Pod
`--previous --sort-by=cpu`

## T11 · An API that answers but cannot serve
Full verbose API readiness path including query string
`/readyz?verbose`

## T12 · Prove a Kubernetes object came back
Expected recovered color and the kubectl verb for changing one field to test a write
`blue patch`

## T13 · Choose repair, replacement or restore
Can the two live members still commit? Give yes/no and required quorum size
`yes 2`

## T14 · Understand a NOSPACE alarm
etcd alarm name for quota exhaustion, then the maintenance operation that returns unused space to the filesystem
`NOSPACE defrag`

## T15 · A broken kubelet client rotation
Current kubelet client symlink basename and the resource abbreviation for pending certificate requests
`kubelet-client-current.pem csr`

## T16 · When a Deployment has zero ready Pods
First child kind below a Deployment, then event reason when it cannot create Pods
`ReplicaSet FailedCreate`

## T17 · Fix the client before touching the API
Which kubectl global flag isolates the repair to the assigned client file?
`--kubeconfig`

## T18 · Read one failure at a time
Give HTTP status numbers for missing authentication and denied authorization, in order
`401 403`

## T19 · Diagnose an unhealthy etcd TLS client
Three etcdctl TLS flags for trusted CA, client certificate and private key
`--cacert --cert --key`

## T20 · When snapshot status hides damage
Command and flag to verify a saved SHA-256 checklist
`sha256sum -c`

## T21 · A healthy member serves the wrong state
Expected invoice batch, then directory flag in the etcd command to trace through the mount
`may --data-dir`

## T22 · Prove a full Kubernetes restore
Name the object identity field to record before snapshot and after restore. Use dot notation
`metadata.uid`

## T23 · Take a snapshot with explicit flags
Environment variable conflicting with an explicit etcdctl --endpoints flag
`ETCDCTL_ENDPOINTS`

## T24 · Sign off a recovery in dependency order
Give the readiness endpoint and the DNS Service name to verify after recovery
`/readyz kube-dns`

## T25 · The API replies while storage is down
Which dependency should be investigated if /version works but readyz reports etcd failed?
`etcd`

## T26 · Two identical names, two different objects
Immutable metadata field that distinguishes the two objects
`metadata.uid`

## T27 · Only the stopped member’s database survives
Restore flag required for an authorized raw backend copy with no appended integrity hash
`--skip-hash-check`

## T28 · A Ready node has an old heartbeat
Name the Lease spec field that must keep advancing after the restart
`renewTime`

## U3 · Build a direct command from the task
Flag for local output only, verb for changing an existing resource in an editor, verb for reading output
`--dry-run=client edit logs`

## W4 · Size three replicas on one node
Allocatable is 4000m and 8192Mi. Give the CPU and memory per main container including units
`950m 2052Mi`

## W5 · Choose the right health probe
Give the three probe keys in order for slow boot, traffic eligibility and restarting a stuck process
`startupProbe readinessProbe livenessProbe`

## W8 · Set priority without forcing preemption
Required priority value and preemptionPolicy
`8999 Never`

## W11 · Deployment, DaemonSet or StatefulSet
Controller for per-node placement, then controller for stable replicas
`DaemonSet StatefulSet`

## W15 · Scale to zero from a queue metric
Choose External for a metric outside Kubernetes. Give the metric name and minimum replica count
`queue_messages_ready 0`

## W16 · Calculate two different replica budgets
3900m and 7600Mi total. Other apps request 1500m and 2800Mi. Three replicas each need a 20m and 40Mi sidecar. Give main-container budgets with units
`700m 1400Mi`

## W17 · Admission, QoS and a missing replica
Which controller reports the rejection and what event reason should you inspect?
`ReplicaSet FailedCreate`

## W20 · CPU peaks during initialization
Peak CPU with observer first and then with setup first, including units
`1150m 800m`

## W21 · Find the CPU added at admission
The admitted Pod has overhead and the rejected one inherited a limit. Name the two configuration kinds in order
`RuntimeClass LimitRange`

## X1a · A worker stops accepting Pods
Give the kubectl command that restores schedulability once maintenance is confirmed complete
`kubectl uncordon w2`

## X1b · A worker stops accepting Pods
Give the systemctl command to enable kubelet persistently and start it now
`systemctl enable --now kubelet`

## X2a · API refusal or storage failure?
Local runtime command to list all containers and the readiness path after repair
`crictl ps -a /readyz`

## X2b · API refusal or storage failure?
Give the default etcd client and peer port numbers in order
`2379 2380`

## X3a · Find the busiest workload accurately
Two kubectl top flags for sorting by CPU and omitting headers
`--sort-by=cpu --no-headers`

## X3b · Find the busiest workload accurately
Give unused requested capacity then the deficit, in millicores with units
`700m 200m`

## X4a · Retrieve the right log stream
Give the log flag for the failed instance and the short grep flag for literal matching
`--previous -F`

## X4b · Retrieve the right log stream
Give the three kubectl logs flags for source labels, timestamps and the requested interval
`--prefix --timestamps --since=10m`

## X5b · The request works on only one path
Does successful port-forward prove that Service IP forwarding and policy both work? Answer yes or no
`no`

## X6a · Grant access without widening scope
Give the binding kind, binding namespace and subject namespace
`RoleBinding reports tools`

## X7a · Prepare the right runtime socket
Give the cri-dockerd socket unit name and the crictl command word to check runtime status
`cri-docker.socket info`

## X7b · Prepare the right runtime socket
Give the kubeadm endpoint selection flag and the absolute containerd socket URI
`--cri-socket unix:///run/containerd/containerd.sock`

## X8a · Replace a join token or a stale address
Give the kubeadm token create flag to emit a complete join command
`--print-join-command`

## X8b · Replace a join token or a stale address
Name the public discovery namespace and its ConfigMap
`kube-public cluster-info`

## X9a · Maintain a cluster without losing evidence
Give the three-word kubeadm command to run on the second control plane
`kubeadm upgrade node`

## X9b · Maintain a cluster without losing evidence
Can a successful status check alone prove the deleted data exists? Answer yes or no
`no`

## X10a · High availability under partial failure
Give the failing host and the verbose readiness path to query directly
`cp2 /readyz?verbose`

## X10b · High availability under partial failure
Is another voter restart safe? Give yes/no and the required number of available voters
`no 2`

## X11b · Render Helm and Kustomize under time pressure
Should the guarded overlay change the image? Give yes/no and the new memory limit
`no 256Mi`

## X12a · CNI, CRI or CSI on the same node?
Name the Tigera custom resource kind and its standard instance name for installation
`Installation default`

## X12b · CNI, CRI or CSI on the same node?
Which cluster-scoped kind records registered storage drivers on a particular node?
`CSINode`

## X13a · An API exists but nothing reconciles
Give the CRD condition and the kubectl command word to discover the served kind
`Established api-resources`

## X13b · An API exists but nothing reconciles
Name the issuer kind and the namespace in which to make it available for this Certificate
`Issuer data`

## X14a · Localhost or the Pod network?
Which IPv4 bind address exposes the listener on all interfaces?
`0.0.0.0`

## X14b · Localhost or the Pod network?
Can both processes independently bind that socket by default? Give yes/no and the conflicting port
`no 8080`

## X15b · Policy directions and port translation
Transport and port to allow at the server Pod
`TCP 8080`

## X17a · A route attaches to the wrong listener
Parent reference field and listener name to use
`sectionName secure`

## X17b · A route attaches to the wrong listener
Permission kind and namespace authorizing the backend
`ReferenceGrant data`

## X19b · A resolver works only for some clients
Missing DNS transport and port
`TCP 53`

## X20a · Stop a bad rollout and pause a good one
Give the rollout undo flag for the requested revision
`--to-revision=2`

## X21b · Update a key without exposing a Secret
Give the kubectl create secret file flag, including the explicit key and path
`--from-file=api-token=/opt/lab/token`

## X23b · Startup failures and blocked maintenance
Current allowed voluntary disruptions and temporary target replica count
`0 3`

## X24b · Place replicas without violating admission
Give the seccomp profile, dropped capability set and allowPrivilegeEscalation value
`RuntimeDefault ALL false`

## X25a · Delayed provisioning and an empty class
Which exact Pod spec field bypasses scheduling and must be avoided?
`nodeName`

## X25b · Delayed provisioning and an empty class
Give the storageClassName value as a double-quoted empty string
`""`

## X26a · One node, one Pod and one retained disk
Current and desired Kubernetes access modes, in full
`ReadWriteOnce ReadWriteOncePod`

## X26b · One node, one Pod and one retained disk
Give the PV spec field and replacement value
`persistentVolumeReclaimPolicy Retain`

## X27a · Mount a block device or recover a claim
Give the container array key and path key for raw block access
`volumeDevices devicePath`

## X27b · Mount a block device or recover a claim
Give the maximum compatible request and reclaim policy that protects this volume
`5Gi Retain`

## m1 · Timed case 01
Give the complete corrected datastore flag and the readiness endpoint
`--etcd-servers=https://127.0.0.1:2379 /readyz`

## m2 · Timed case 02
Give the three-word live save command followed by the offline status command for etcd 3.6
`etcdctl snapshot save etcdutl snapshot status`

## m10 · Timed case 10
Name the two Gateway API kinds to create and the backend Service port
`Gateway HTTPRoute 80`

## m11 · Timed case 11
Give the permission kind, its namespace and the permitted target name
`ReferenceGrant data orders`

## m12 · Timed case 12
Give the systemctl command to start the runtime now and at future boots
`systemctl enable --now containerd`

## m14 · Timed case 14
Give the new sole default class, target claim size and in-Pod command to check mounted capacity
`fast 8Gi df -h /data`

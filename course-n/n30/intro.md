#### Expose studio/web as ClusterIP Service web on 80 targeting 8080. In studio create standalone ReplicaSet lookup and Deployment dns, each with two replicas, label app equal to its controller name and container tools using busybox:1.36 sleeping 3600. From lookup save nslookup of web.studio.svc.cluster.local in ~/lookup.txt. From dns save kubernetes.default.svc.cluster.local in ~/dns.txt.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.

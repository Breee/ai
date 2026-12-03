---
name: k8s-triage
description: Diagnose Kubernetes workload, scheduling, service or network failures.
---
Confirm kubeconfig context and namespace. Inspect workload conditions, pod container states and bounded events. Pending: scheduling/PVC; Waiting: image/config; terminated: exit reason and previous logs; unready: probes and dependencies. For service failures compare selectors, EndpointSlices, ports, DNS and policy. Query only relevant fields; avoid Secret objects and full cluster dumps. Distinguish observation from inference. For past outages, load `observability` and query kube_* metrics.

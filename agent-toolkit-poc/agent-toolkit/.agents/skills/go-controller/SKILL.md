---
name: go-controller
description: Implement or review Kubernetes controllers written in Go.
---
Reconcile from observed state; ensure repeated reconciliation converges. Respect ownership, deletion and finalizers; use conflict-safe updates and context cancellation. Avoid status writes when unchanged. Test repeat reconciliation, deletion and error paths; use envtest for API semantics that fake clients omit. Inspect pinned controller-runtime APIs before changes.

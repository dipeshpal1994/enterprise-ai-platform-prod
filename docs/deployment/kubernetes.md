# Kubernetes Deployment

Kubernetes manifests live under:

```text
kubernetes/
```

## Layout

```text
kubernetes/base
kubernetes/overlays/dev
kubernetes/overlays/prod
```

The base manifests include:

- deployment
- service
- configmap
- secret
- horizontal pod autoscaler
- kustomization

## Render

```bash
kubectl kustomize kubernetes/overlays/dev
kubectl kustomize kubernetes/overlays/prod
```

## Apply

```bash
kubectl apply -k kubernetes/overlays/dev
```

## Production Follow-Ups

- external secret provider
- ingress controller
- TLS certificates
- migration job
- resource tuning
- pod disruption budget
- network policies

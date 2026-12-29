---
title: "k8s-prerequisites"
doc-id: "mb-539e6915"
updated: "2026-12-28"
type: manual-page
tags: ["hosting"]
aliases: ["mb-539e6915"]
---
# [Kubernetes Prerequisites](#kubernetes-prerequisites)

To get Anvil up and running in Kubernetes, you’ll need a few tools installed on your local machine. These will allow you to manage the deployment.

## [Kubectl](#kubectl)

Kubectl is the Kubernetes command-line tool, allowing you to run commands against Kubernetes clusters. [Download it here](https://kubernetes.io/docs/tasks/tools/#kubectl).

## [Helm](#helm)

Helm allows you to manage versioned releases inside Kubernetes. We use it to install and manage the [Anvil Operator](../operator). [Download it here](https://helm.sh/docs/intro/install/).

## [Kubernetes UI](#kubernetes-ui)

While it is possible to manage all aspects of a Kubernetes cluster via `kubectl` directly, there are many management tools that offer higher-level control over your cluster resources. You’ll need one of them - we recommend [Freelens](https://freelensapp.github.io/) or [K9s](https://github.com/derailed/k9s/releases).

## Links

- **Uses:** [[[default:anvil-docs/enterprise/deployment/kubernetes/installation]]](C:/dev/project-library-global/anvil-docs/enterprise/deployment/kubernetes/installation.md) (installing).
- **Topics:** hosting.

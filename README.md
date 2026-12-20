# GPU Serving, Enterprise AI Gateway & Zero-Trust Event Mesh on Amazon EKS (`eks-gpu-llm-gateway`)

Production GPU Inference, Unified AI Gateway, and Event-Driven Streaming Platform on Amazon EKS (`v1.31`, `ap-southeast-2`). Covers 14 core GPU/AI Gateway tools plus Strimzi KRaft Kafka, Istio `STRICT` mTLS, and AWS EBS CSI dynamic storage.

## End-to-End Architecture & Pod Communication Flow

1. **Ingress & Token Governance (`Envoy AI Gateway`):** Enforces JWT auth and Token-Per-Minute (`TPM`) rate limits at the cluster edge before forwarding requests to `litellm-ai-gateway.mlops.svc:4000`.
2. **Sub-5ms Semantic Cache (`LiteLLM Proxy` + `Redis`):** LiteLLM hashes incoming prompts and checks `redis-cache.mlops.svc:6379` over TCP. Cache hits return in `<5ms` at `$0.00` GPU compute; cache misses route to quantized GPU engines or Amazon Bedrock fallback.
3. **Partitioned GPU Serving (`vLLM` AWQ, `Triton`, `KubeRay`, `TensorRT-LLM` + `AWS EFA/NCCL`):** Scheduled onto tainted Spot GPU nodes (`g4dn.xlarge`) managed by `NVIDIA GPU Operator`, partitioned via `Time-Slicing` (`4x` shares) or `MIG`, and monitored by `DCGM Exporter`.
4. **Async Burst & Scale-to-Zero (`KRaft Kafka` + `KEDA` + `Istio STRICT mTLS`):** Batch prompts published to Kafka (`my-cluster`, backed by AWS EBS CSI) trigger KEDA to wake `async-llm-consumer` pods (`0 -> 5 -> 0`) with `2/2` Envoy mTLS sidecars (`PeerAuthentication: STRICT`).
5. **Model Governance (`MLflow` + `S3 IRSA` + `Databricks`):** Quantization benchmarks log passwordlessly to encrypted S3 via OIDC IRSA before promotion to Databricks Unity Catalog.

## Live Verification & FinOps Teardown
- Verified `11/11` Argo CD applications healthy, `2/2` Istio mTLS sidecar injection, KEDA `0 -> 2 -> 0` queue scaling, and `$0.00` overnight teardown (`kubectl delete pvc --all -A` + `terraform destroy`).

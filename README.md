# GPU Serving & Enterprise AI Gateway on Amazon EKS (`eks-gpu-llm-gateway`)

**Project 2 (Days 5–9 | Dec 23–27) — All 14 Tools Covered:**
Self-hosted quantized LLM serving on private Spot GPU nodes (`g4dn.xlarge`, scale-to-zero), GPU Time-Slicing & MIG specs, DCGM telemetry, KEDA queue-based autoscaling, unified LiteLLM + Redis semantic caching, Envoy AI Gateway token rate limits, MLflow + Databricks registry handoff, and TensorRT-LLM + AWS EFA/NCCL distributed specs.

## Tools Covered (`14 / 14`)
* **Day 5 (GPU NodePool & NVIDIA Stack):** `#20` NVIDIA GPU Operator, `#21` NVIDIA MIG & GPU Time-Slicing, `#22` NVIDIA DCGM Exporter, Karpenter Private GPU `NodePool` (`g4dn.xlarge` Spot, min `0`)
* **Day 6 (High-Throughput Inference):** `#23` vLLM, `#24` Quantization (AWQ / FP8), `#25` KubeRay (Ray Serve), `#38` NVIDIA Triton Inference Server
* **Day 7 (Unified AI Gateway & Autoscaling):** `#26` LiteLLM Proxy + Redis Semantic Cache, `#41` KEDA Queue Autoscaling, `#50` Envoy / Kong AI Gateway Token Rate Limits
* **Days 8–9 (Registry & Distributed Specs):** `#13` Databricks, `#31` MLflow + S3 IRSA, `#46` AWS EFA & NVIDIA NCCL, `#47` TensorRT-LLM

import os, json, time, threading
from fastapi import FastAPI
from kafka import KafkaProducer, KafkaConsumer

app = FastAPI(title="Async Event-Driven LLM Inference Gateway")
BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "llm-events-cluster-kafka-bootstrap.kafka.svc:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "llm-inference-requests")
LITELLM_ENDPOINT = os.getenv("LITELLM_URL", "http://mlops.svc")

@app.post("/v1/async-infer/{batch_size}")
def enqueue_prompts(batch_size: int = 10):
    producer = KafkaProducer(
        bootstrap_servers=BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )
    for i in range(batch_size):
        producer.send(TOPIC, {"request_id": i, "prompt": f"Summarize EKS runbook #{i}", "ts": time.time()})
    producer.flush()
    return {"queued": batch_size, "topic": TOPIC}

def worker_loop():
    while True:
        try:
            consumer = KafkaConsumer(
                TOPIC,
                bootstrap_servers=BOOTSTRAP,
                group_id="llm-async-workers",
                auto_offset_reset="earliest",
                value_deserializer=lambda m: json.loads(m.decode("utf-8"))
            )
            for msg in consumer:
                print(f"Dispatching queued prompt to LiteLLM Gateway: {msg.value}", flush=True)
        except Exception as e:
            print(f"Waiting for Kafka broker: {e}", flush=True)
            time.sleep(5)

if os.getenv("RUN_WORKER", "false").lower() == "true":
    threading.Thread(target=worker_loop, daemon=True).start()

"""MLflow deployment."""
import json
import mlflow
from mlflow.models import ModelSignature
from agent import agent_graph

def log_agent(target: str = "dev"):
    """Log agent to MLflow."""
    with mlflow.start_run(run_name=f"housing-agent-{target}"):
        schema = ModelSignature(
            inputs={"messages": list, "user_id": str, "session_id": str},
            outputs={"messages": list, "suburb_results": dict},
        )
        model_info = mlflow.langchain.log_model(
            lc_model=agent_graph,
            artifact_path="housing_agent",
            signature=schema,
            input_example={
                "messages": [{"role": "user", "content": "Find suburbs under $700/week"}],
                "user_id": "user-123",
                "session_id": "session-456",
            },
            pip_requirements=[
                "langgraph>=0.2", "langchain-core>=0.3", "langchain-databricks>=0.3",
                "mlflow>=2.16", "databricks-sdk", "psycopg2-binary",
            ],
        )
        print(f"✅ Agent logged: {model_info.model_uri}")
        return model_info

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "dev"
    log_agent(target)

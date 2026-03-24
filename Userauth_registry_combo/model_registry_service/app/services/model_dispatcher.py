from ..executors.artifact_executor import ArtifactExecutor
from ..executors.semantic_executor import SemanticExecutor
from ..executors.hybrid_executor import HybridExecutor

def get_executor(model_version):
    model_type = model_version.model_type
    framework = model_version.framework

    if model_type == "artifact":

        if framework == "sklearn":
            return ArtifactExecutor(
                artifact_path=model_version.artifact_path,
                output_schema=model_version.output_schema
            )

        else:
            raise ValueError(f"Unsupported framework for artifact model:{framework}")
   
    elif model_type == "semantic_classifier":

        return SemanticExecutor(
            config=model_version.config
        )    
    
    elif model_type == "hybrid_classifier":
        return HybridExecutor(config=model_version.config)
    

    else:
        raise ValueError(f"Unsupported model type: {model_type}")
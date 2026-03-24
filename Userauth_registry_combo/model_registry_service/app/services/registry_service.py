from sqlalchemy.orm import Session
from datetime import datetime
import os
import shutil
import json

from .. import models
from .model_dispatcher import get_executor

def create_model(
    db: Session,
    name: str,
    description: str,
    task_type: str,
    owner_id: str,
    created_by: str  
):
    existing_model = db.query(models.Model).filter(
        models.Model.name == name,
        models.Model.owner_id == owner_id,
        models.Model.is_deleted == False  
    ).first()

    if existing_model:
        raise ValueError("Model with this name already exists")

    new_model = models.Model(
        name=name,
        description=description,
        task_type=task_type,
        owner_id=owner_id,
        created_by=created_by,  
        updated_by=created_by   
    )

    db.add(new_model)
    db.commit()
    db.refresh(new_model)

    return new_model


def list_models(db: Session, owner_id: str):
    return db.query(models.Model).filter(
        models.Model.owner_id == owner_id,
        models.Model.is_deleted == False  
    ).all()


def count_models(db: Session, owner_id: str):
    return db.query(models.Model).filter(
        models.Model.owner_id == owner_id,
        models.Model.is_deleted == False  
    ).count()


def get_model_by_id(db: Session, model_id: str, owner_id: str):
    return db.query(models.Model).filter(
        models.Model.id == model_id,
        models.Model.owner_id == owner_id,
        models.Model.is_deleted == False  
    ).first()

def create_model_version(
    db: Session,
    model_id: str,
    version: str,
    model_type: str,
    framework: str = None,
    artifact_path: str = None,
    config: dict = None,
    input_schema: dict = None,
    output_schema: dict = None,
    status: str = "experimental",
    is_active: bool = False,
    owner_id: str = None,
    created_by: str = None 
):

    model = db.query(models.Model).filter(
        models.Model.id == model_id,
        models.Model.owner_id == owner_id,
        models.Model.is_deleted == False 
    ).first()

    if not model:
        raise ValueError("Model not found")

    existing_version = db.query(models.ModelVersion).filter(
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.version == version,
        models.ModelVersion.is_deleted == False  
    ).first()

    if existing_version:
        raise ValueError("Version already exists for this model")

    final_artifact_path = None

    if model_type == "artifact":
        if not artifact_path:
            raise ValueError("artifact_path is required for artifact model type")

        if not os.path.exists(artifact_path):
            raise ValueError("Provided artifact file does not exist")

        storage_dir = os.path.join(
            "storage",
            "artifacts",
            model.name,
            model_id,
            version
        )

        os.makedirs(storage_dir, exist_ok=True)
        destination_path = os.path.join(storage_dir, "model.pkl")
        shutil.copy2(artifact_path, destination_path)
        final_artifact_path = destination_path

    else:
        if not config:
            raise ValueError("config is required for non-artifact model types")

    if is_active:
        db.query(models.ModelVersion).filter(
            models.ModelVersion.model_id == model_id,
            models.ModelVersion.is_active == True,
            models.ModelVersion.is_deleted == False  
        ).update({"is_active": False})

    new_version = models.ModelVersion(
        model_id=model_id,
        version=version,
        model_type=model_type,
        framework=framework,
        artifact_path=final_artifact_path,
        config=config,
        input_schema=input_schema,
        output_schema=output_schema,
        status=status,
        is_active=is_active,
        created_by=created_by,  
        updated_by=created_by   
    )

    db.add(new_version)
    db.commit()
    db.refresh(new_version)

    return new_version


def list_model_versions(db: Session, model_id: str, owner_id: str):
    model = get_model_by_id(db, model_id, owner_id)

    if not model:
        raise ValueError("Model not found")

    return db.query(models.ModelVersion).filter(
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.is_deleted == False  
    ).all()


def activate_model_version(db: Session, model_id: str, version_id: str, owner_id: str, updated_by: str):  
    model = get_model_by_id(db, model_id, owner_id)

    if not model:
        raise ValueError("Model not found")

    version = db.query(models.ModelVersion).filter(
        models.ModelVersion.id == version_id,
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.is_deleted == False  
    ).first()

    if not version:
        raise ValueError("Version not found")

    db.query(models.ModelVersion).filter(
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.is_deleted == False  
    ).update({"is_active": False})

    version.is_active = True
    version.status = "production"
    version.updated_by = updated_by  

    db.commit()
    db.refresh(version)

    return version

def soft_delete_model(db: Session, model_id: str, owner_id: str, updated_by: str):
    model = get_model_by_id(db, model_id, owner_id)

    if not model:
        raise ValueError("Model not found")

    model.is_deleted = True
    model.updated_by = updated_by 

    db.commit()

    return {"message": "Model deleted successfully"}

def validate_input_schema(input_data: dict, schema: dict):
    for field, rules in schema.items():
        field_type = rules.get("type")
        required = rules.get("required", False)

        if required and field not in input_data:
            raise ValueError(f"Missing Required Field: {field}")

        if field in input_data:
            value = input_data[field]

            if field_type == "string" and not isinstance(value, str):
                raise ValueError(f"Field '{field}' must be a string")

            if field_type == "int" and not isinstance(value, int):
                raise ValueError(f"Field '{field}' must be an integer")

            if field_type == "float" and not isinstance(value, (int, float)):
                raise ValueError(f"Field '{field}' must be a float")

            if field_type == "bool" and not isinstance(value, bool):
                raise ValueError(f"Field '{field}' must be a boolean")


def run_inference(db: Session, model_id: str, input_data: dict, owner_id: str):
    model = get_model_by_id(db, model_id, owner_id)

    if not model:
        raise ValueError("Model not found")

    active_version = db.query(models.ModelVersion).filter(
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.is_active == True,
        models.ModelVersion.is_deleted == False  
    ).first()

    if not active_version:
        raise ValueError("No active version available")

    validate_input_schema(input_data, active_version.input_schema)

    executor = get_executor(active_version)
    output = executor.predict(input_data)

    log = models.InferenceLog(
        model_version_id=active_version.id,
        input_data=input_data,
        output_data=output
    )

    db.add(log)
    db.commit()

    return output

def get_version_metrics(db: Session, model_id: str, version_id: str, owner_id: str):
    model = get_model_by_id(db, model_id, owner_id)

    if not model:
        raise ValueError("Model not found")

    version = db.query(models.ModelVersion).filter(
        models.ModelVersion.id == version_id,
        models.ModelVersion.model_id == model_id,
        models.ModelVersion.is_deleted == False 
    ).first()

    if not version:
        raise ValueError("Version not found")

    if not version.artifact_path:
        raise ValueError("Metrics not available for non-artifact model types")

    artifact_dir = os.path.dirname(version.artifact_path)
    metrics_path = os.path.join(artifact_dir, "metrics.json")

    if not os.path.exists(metrics_path):
        raise ValueError("Metrics file not found")

    with open(metrics_path, "r") as f:
        metrics = json.load(f)

    return metrics
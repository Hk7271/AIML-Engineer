from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from typing import Dict

from ..database import get_db
from ..schemas import ModelCreate,ModelResponse, ModelVersionCreate, ModelVersionResponse
from ..services import registry_service

router = APIRouter()

@router.post("/models", response_model=ModelResponse)
def create_model_endpoint(
    model_data: ModelCreate,
    db: Session = Depends(get_db)
):
    try:
        model = registry_service.create_model(
            db = db,
            name = model_data.name,
            description= model_data.description,
            task_type=model_data.task_type
        )
        return model
    

    except ValueError as e :
        raise HTTPException(status_code=400, detail=str(e))
    

@router.get("/models",response_model=list[ModelResponse])
def list_models_endpoint(db: Session = Depends(get_db)):
    model_list = registry_service.list_models(db)
    return model_list

@router.get("/models/count")
def count_models_endpoint(db: Session= Depends(get_db)):
    total = registry_service.count_models(db)
    return {"total_models":total}

@router.get("/models/{model_id}", response_model=ModelResponse)
def get_model_endpoint(model_id: str,db: Session = Depends(get_db)):
    model = registry_service.get_model_by_id(db, model_id)

    if not model:
        raise HTTPException(status_code=404, detail="Model not Found")
    
    return model

@router.post("/models/{model_id}/versions",
             response_model=ModelVersionResponse)
def create_version_endpoint(
    model_id: str,
    version_data: ModelVersionCreate,
    db: Session = Depends(get_db)
):
    try:
        version = registry_service.create_model_version(
            db=db,
            model_id=model_id,
            version=version_data.version,
            model_type=version_data.model_type,   
            framework=version_data.framework,   
            artifact_path=version_data.artifact_path,  
            config=version_data.config,   
            input_schema=version_data.input_schema,
            output_schema=version_data.output_schema,
            status=version_data.status,
            is_active=version_data.is_active
        )
        return version

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/models/{model_id}/versions",
            response_model=list[ModelVersionResponse])
def list_versions_endpoint(
    model_id: str,
    db: Session = Depends(get_db)
):
    try:
        versions = registry_service.list_model_versions(db, model_id)
        return versions
    except ValueError as e :
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/models/{model_id}/schema")
def get_model_schema_endpoint(
    model_id: str,
    db: Session = Depends(get_db)
):
    try: 
        schema = registry_service.get_active_model_schema(db, model_id)
        return schema
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.patch("/models/{model_id}/versions/{version_id}/activate",
              response_model=ModelVersionResponse)
def activate_version_endpoint(model_id: str, version_id: str, db:Session = Depends(get_db)):
    try:
        version = registry_service.activate_model_version(
            db=db,
            model_id=model_id,
            version_id=version_id
        )
        return version
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/models/{model_id}/predict")
def predict_endpoint(
    model_id : str,
    input_data: dict = Body(...),
    db: Session = Depends(get_db)
):
    try:
        result = registry_service.run_inference(
            db = db,
            model_id=model_id,
            input_data=input_data
        )
        return result
    except ValueError as e :
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/models/{model_id}/versions/{version_id}/metrics")
def get_metrics_endpoint(
    model_id : str,
    version_id : str,
    db: Session = Depends(get_db)
):
    try:
        metrics = registry_service.get_version_metrics(
            db=db,
            model_id=model_id,
            version_id=version_id
        )
        return metrics
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
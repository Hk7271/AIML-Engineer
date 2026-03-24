from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime


class ModelCreate(BaseModel):
    name: str
    description: Optional[str] = None
    task_type : str
    


class ModelResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    task_type: str
    created_at: datetime
    updated_at: datetime

class ModelVersionCreate(BaseModel):
    version : str
    model_type: str
    framework: Optional[str]=None
    artifact_path: Optional[str] = None
    config: Optional[Dict] = None
    input_schema: Dict
    output_schema: Dict
    status: str = "experimental"
    is_active: bool = False

class ModelVersionResponse(BaseModel):
    id: str
    model_id : str
    version: str
    model_type: str
    framework: Optional[str]
    artifact_path: Optional[str]
    config: Optional[Dict]
    input_schema: Dict
    output_schema: Dict
    status: str
    is_active: bool


    class Config:
        from_attributes =True
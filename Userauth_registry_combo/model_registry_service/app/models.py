import uuid 
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.orm import relationship
from .database import Base


class Model(Base):
    __tablename__ = "models"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    description = Column(String)
    task_type = Column(String)

    owner_id = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String, nullable=False)  

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow) 
    updated_by = Column(String, nullable=True) 

    is_deleted = Column(Boolean, default=False)  

    versions = relationship("ModelVersion", back_populates="model")

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.sqlite import JSON

class ModelVersion(Base):
    __tablename__ = "model_versions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    model_id = Column(String, ForeignKey("models.id"), nullable=False)

    version = Column(String, nullable=False)

    model_type = Column(String, nullable=False)
    framework = Column(String, nullable=True)

    artifact_path = Column(String, nullable=True)
    config = Column(JSON, nullable=True)

    input_schema = Column(JSON, nullable=False)
    output_schema = Column(JSON, nullable=False)

    status = Column(String, default="experimental")
    is_active = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String, nullable=False)  

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  
    updated_by = Column(String, nullable=True)  
    is_deleted = Column(Boolean, default=False) 

    model = relationship("Model", back_populates="versions")


class ModelMetric(Base):
    __tablename__ = "model_metrics"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    model_version_id = Column(String, ForeignKey("model_versions.id"),nullable=False)

    metrics_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    model_version = relationship("ModelVersion", backref="metrics")




class InferenceLog(Base):
    __tablename__ = "inference_logs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    model_version_id = Column(String, ForeignKey("model_versions.id"), nullable=False)

    input_data= Column(JSON, nullable=False)
    output_data = Column(JSON, nullable=False)

    timestamp = Column(DateTime, default=datetime.utcnow)
    model_version = relationship("ModelVersion", backref="logs")

    
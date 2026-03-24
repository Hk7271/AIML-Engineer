import pickle 
from .base_executor import BaseExecutor

class ArtifactExecutor(BaseExecutor):
    def __init__(self, artifact_path: str, output_schema : dict ):
        self.artifact_path = artifact_path
        self.output_schema = output_schema

        with open(self.artifact_path,"rb") as f:
            self.model = pickle.load(f)  

    def predict(self, input_data)->dict:

        if len(input_data) == 1:
            input_value = list(input_data.values())[0]
            prediction = self.model.predict([input_value])[0]

        else:
            prediction = self.model.predict([list(input_data.values())])[0] 

        output_field = list(self.output_schema.keys())[0]
        

        if hasattr(prediction, "item"):
            prediction = prediction.item()
        return{
            output_field: prediction
        }    

from pydantic import BaseModel

class HeartDiseaseInput(BaseModel):
    age: float
    sex: float
    cp: float
    trestbps: float
    chol: float
    fbs: float
    restecg: float
    thalach: float
    exang: float
    oldpeak: float
    slope: float
    ca: float
    thal: float

    class Config:
        json_schema_extra = {
            "example": {
                "age": 63.0,
                "sex": 1.0,
                "cp": 3.0,
                "trestbps": 145.0,
                "chol": 233.0,
                "fbs": 1.0,
                "restecg": 0.0,
                "thalach": 150.0,
                "exang": 0.0,
                "oldpeak": 2.3,
                "slope": 0.0,
                "ca": 0.0,
                "thal": 1.0
            }
        }

from pydantic import BaseModel, Field
from typing import Literal

class ShoppingData(BaseModel):
    Administrative: float
    Administrative_Duration: float
    Informational: float
    Informational_Duration: float
    ProductRelated: float
    ProductRelated_Duration: float
    BounceRates: float
    ExitRates: float
    PageValues: float
    SpecialDay: float
    Month: int
    OperatingSystems: int
    Browser: int
    Region: int
    TrafficType: int
    VisitorType: Literal["Returning_Visitor", "New_Visitor", "Other"]
    Weekend: int

    
class Prediction(BaseModel):
    prediction: bool
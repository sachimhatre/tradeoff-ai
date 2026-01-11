from pydantic import BaseModel
from typing import List

class CompareRequest(BaseModel):
    options: List[str]
    constraints: List[str]

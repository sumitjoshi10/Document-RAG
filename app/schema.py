from pydantic import BaseModel
from typing import List, Optional





# ---------- Query API ----------

class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    answer: str
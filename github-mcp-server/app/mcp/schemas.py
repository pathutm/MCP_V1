# Pydantic input/output schemas
from pydantic import BaseModel
from typing import Optional

class CreateRepoInput(BaseModel):
    name: str
    private: Optional[bool] = False

class CreateBranchInput(BaseModel):
    owner: str
    repo: str
    new_branch: str
    from_ref: str

class ListReposInput(BaseModel):
    owner: str

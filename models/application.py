from pydantic import BaseModel, Field, field_validator,HttpUrl,ConfigDict
from datetime import date
from enum import Enum
class Status(Enum):
    APPLIED = "applied"
    SCREENING = "screening"
    INTERVIEWING ="interviewing"
    REJECTED = "rejected"
    OFFER = "offer"
    WITHDRAWN = "withdrawn"


class ApplicationBase(BaseModel):
    company : str = Field(min_length=1,max_length=50)
    job_title : str = Field(min_length=3,max_length=100)
    application_date : date
    status : Status
    job_url : HttpUrl
    location : str
    notes : str | None
class ApplicationRead(ApplicationBase):
    id: int 
class ApplicationPost(ApplicationBase):
    pass
class ApplicationUpdate(ApplicationBase):
    model_config = ConfigDict(extra="forbid")
    company : str | None = Field(default=None,min_length=1,max_length=50)
    job_title : str | None = Field(default=None,min_length=3,max_length=20)
    application_date : date | None =None
    status : Status | None =None
    job_url : HttpUrl | None =None
    location : str | None =None
    notes : str | None =None
 
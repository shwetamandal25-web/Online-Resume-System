from pydantic import BaseModel, Field


class ResumeCreate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    location: str | None = None
    linkedin: str | None = None
    github: str | None = None

    summary: str | None = Field(
        default=None,
        max_length=1500
    )


class ResumeResponse(ResumeCreate):
    id: int
    user_id: int

    model_config = {
        "from_attributes": True
    }
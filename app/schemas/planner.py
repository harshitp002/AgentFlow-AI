from pydantic import BaseModel, Field


class PlannerOutput(BaseModel):
    tasks: list[str] = Field(
        description="List of tasks the supervisor should execute."
    )

    reason: str = Field(
        description="Reason why these tasks were selected."
    )
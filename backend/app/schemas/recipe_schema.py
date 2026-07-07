from typing import Annotated

from pydantic import BaseModel, Field


class IngredientInput(BaseModel):
    name: str = Field(min_length=1)
    quantity: str = Field(min_length=1)
    unit: str | None = None


class StepInput(BaseModel):
    index: int = Field(ge=1)
    text: str = Field(min_length=1)
    duration_seconds: int | None = Field(default=None, ge=1)


class RecipeCreateInput(BaseModel):
    name: str = Field(min_length=1)
    description: str | None = None
    ingredients: list[IngredientInput] = Field(default_factory=list)
    steps: list[StepInput] = Field(min_length=1)
    category: str | None = None
    difficulty: str | None = None
    estimated_time: int | None = Field(default=None, ge=0)
    servings: int | None = Field(default=None, gt=0)
    tags: list[str] | None = None


class RecipeUpdateInput(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    description: str | None = None
    ingredients: list[IngredientInput] | None = None
    steps: list[StepInput] | None = None
    category: str | None = None
    difficulty: str | None = None
    estimated_time: int | None = Field(default=None, ge=0)
    servings: int | None = Field(default=None, gt=0)
    tags: list[str] | None = None

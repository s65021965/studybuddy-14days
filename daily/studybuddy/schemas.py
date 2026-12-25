from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(description="Exactly four different options")
    correct_index: int = Field(description="Index of the correct option, 0 to 3")

    @field_validator("options")
    @classmethod
    def four_options(cls, value):
        if len(value) != 4 or len(set(value)) != 4:
            raise ValueError("need exactly four different options")
        return value

    @field_validator("correct_index")
    @classmethod
    def index_in_range(cls, value):
        if not 0 <= value <= 3:
            raise ValueError("correct_index must be between 0 and 3")
        return value


class Quiz(BaseModel):
    questions: list[QuizQuestion]
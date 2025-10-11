from typing import Any, Dict, List
from pydantic import BaseModel, Field
from langchain_core.output_parsers.pydantic import PydanticOutputParser

class Summary(BaseModel):
    summary: str = Field(description="summary content"),
    facts: List[str] = Field(description="interesting facts about them")
    
    def to_dictionary(self) -> Dict[str, Any]:
        return {
            "summary": self.summary,
            "facts": self.fact
        }

summary_parser = PydanticOutputParser(pydantic_object=Summary)
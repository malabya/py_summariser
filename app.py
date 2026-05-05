import fastapi
import llm
import validator
from pydantic import BaseModel

app = fastapi.FastAPI()


class ContentRequest(BaseModel):
    content: str


class ContentResponse(BaseModel):
    title: str
    seo_title: str
    tags: list[str]
    meta_description: str

@app.post("/summarize", response_model=ContentResponse)
async def summarize_content(request: ContentRequest):
    content = request.content

    summary, error = llm.summarize(content)
    if error:
        raise fastapi.HTTPException(
            status_code=500, detail=error)

    is_valid, validation_message = validator.validate_response_content(
        summary)
    if not is_valid:
        raise fastapi.HTTPException(
            status_code=400, detail=validation_message)

    return summary

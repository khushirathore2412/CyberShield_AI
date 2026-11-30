
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from reports.news_result import generate_news_result

router = APIRouter()


class NewsRequest(BaseModel):
    text: str


@router.post("/analyze")
async def analyze_news(request: NewsRequest):

    news_text = request.text.strip()

    # Step 1: Validate news text
    if not news_text:
        raise HTTPException(
            status_code=400,
            detail="News text cannot be empty"
        )

    if len(news_text) > 10000:
        raise HTTPException(
            status_code=413,
            detail="News text exceeds 10000 characters"
        )

    # Step 2: Generate analysis report
    analysis_report = generate_news_result(news_text)

    # Step 3: Return final response
    return {
        "status": "completed",
        "analysis": analysis_report
    }

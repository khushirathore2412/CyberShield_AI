
def generate_news_result(news_text):

    return {
        "module": "AI Fake News Detection",
        "status": "received",
        "analysis_mode": "demo",

        "news_analysis": {
            "classification": "not_assessed",
            "confidence": None,
            "risk_level": "not_assessed"
        },

        "claim": news_text,

        "verification": {
            "sources_checked": [],
            "supporting_evidence": [],
            "contradicting_evidence": []
        },

        "message": (
            "News text received successfully. "
            "Actual AI fact-checking and source verification "
            "integration is pending."
        )
    }

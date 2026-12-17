import os
import json
import httpx
from fastapi import HTTPException
from app.schemas.ai import TextSimplificationRequest, TextSimplificationResponse

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

class AIService:
    @staticmethod
    async def simplify_text(request_data: TextSimplificationRequest) -> TextSimplificationResponse:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500,
                detail="GROQ_API_KEY is not configured in backend environment variables."
            )

        context_info = f"From the book: '{request_data.book_title}'" if request_data.book_title else "Standalone passage"
        escaped_text = request_data.text.replace('"', '\\"')

        prompt = f"""
                You are an expert literary assistant helping readers digest difficult, complex, or archaic English literature.
                Context: {context_info}
                Selected Text:
                "{request_data.text}"

                Task:
                1. Provide a clear, simplified modern English translation of the selected text.
                2. Provide a 1-2 sentence takeaway summary of what is happening or meant.
                3. Identify 2-6 difficult or notable words/phrases in the passage and provide a simple modern definition and a 1-word synonym for each.

                Respond ONLY with a valid JSON object. Do NOT include markdown code fences (```json or ```), commentary, or extra text.

                Strict JSON Output Format:
                {{
                "original_text": "{escaped_text}",
                "simplified_text": "Modern clear version of the text...",
                "summary": "Key takeaway in 1-2 sentences...",
                "key_vocabulary": [
                    {{
                    "word": "difficult_word",
                    "definition": "Simple explanation...",
                    "simple_synonym": "synonym"
                    }}
                ]
                }}
                """

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

        payload = {
            "model": "openai/gpt-oss-120b",
            "messages": [
                {
                    "role": "user",
                    "content": prompt.strip()
                }
            ],
            "temperature": 0.3,
            "response_format": {"type": "json_object"}
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(GROQ_API_URL, headers=headers, json=payload)

            if response.status_code != 200:
                error_detail = response.json().get("error", {}).get("message", "Failed to contact Groq API")
                raise HTTPException(status_code=response.status_code, detail=f"Groq API Error: {error_detail}")

            data = response.json()
            if not data.get("choices") or len(data["choices"]) == 0:
                raise HTTPException(status_code=500, detail="Groq API returned an empty response choices list.")

            content_text = data["choices"][0]["message"]["content"].strip()
            cleaned_text = content_text.replace("```json", "").replace("```", "").strip()

            parsed_data = json.loads(cleaned_text)

            return TextSimplificationResponse(
                original_text=request_data.text,
                simplified_text=parsed_data.get("simplified_text", request_data.text),
                summary=parsed_data.get("summary", ""),
                key_vocabulary=parsed_data.get("key_vocabulary", [])
            )

        except json.JSONDecodeError:
            raise HTTPException(status_code=500, detail="Failed to parse structured JSON from Groq AI model output.")
        except httpx.RequestError as exc:
            raise HTTPException(status_code=503, detail=f"Network error communicating with Groq API: {str(exc)}")

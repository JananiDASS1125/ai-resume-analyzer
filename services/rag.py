import os
import requests
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# Using HuggingFace Inference API - no local model download needed!
API_URL = "https://router.huggingface.co/hf-inference/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

def build_prompt(
    resume_text: str,
    job_description: str,
    matching_skills: list,
    missing_skills: list,
    match_score: float
) -> str:
    """Build a structured prompt for the LLM"""
    prompt = f"""<s>[INST] You are an expert career coach and resume advisor.

A candidate has applied for a job. Analyze their profile and give specific improvement suggestions.

RESUME SUMMARY:
{resume_text[:1000]}

JOB DESCRIPTION:
{job_description[:500]}

MATCH SCORE: {match_score}%

SKILLS CANDIDATE HAS: {', '.join(matching_skills) if matching_skills else 'None matched'}

SKILLS CANDIDATE IS MISSING: {', '.join(missing_skills) if missing_skills else 'None missing'}

Please provide:
1. 3 specific suggestions to improve the resume
2. 2 skills to prioritize learning
3. 1 overall career advice

Keep each point concise and actionable. [/INST]"""
    return prompt

def query_llm(prompt: str) -> str:
    payload = {
    "model": "mistralai/Mistral-7B-Instruct-v0.2",
    "messages": [
        {"role": "user", "content": prompt}
    ],
    "max_tokens": 400,
    "temperature": 0.7
}
    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)

        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]

        elif response.status_code == 503:
            return "Model is loading, please try again in 20 seconds."

        elif response.status_code == 401:
            return "Invalid HuggingFace token. Please check your .env file."

        else:
            return f"API error: {response.status_code} - {response.text}"

    except requests.exceptions.Timeout:
        return "Request timed out. Please try again."
    except Exception as e:
        return f"Error: {str(e)}"

def generate_suggestions(
    resume_text: str,
    job_description: str,
    matching_skills: list,
    missing_skills: list,
    match_score: float
) -> dict:
    """Main RAG suggestion function"""
    
    # Build prompt
    prompt = build_prompt(
        resume_text=resume_text,
        job_description=job_description,
        matching_skills=matching_skills,
        missing_skills=missing_skills,
        match_score=match_score
    )

    # Query LLM
    suggestions = query_llm(prompt)

    return {
        "suggestions": suggestions,
        "prompt_used": "Mistral-7B-Instruct-v0.2",
        "missing_skills_addressed": missing_skills
    }
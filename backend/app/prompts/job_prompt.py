JOB_ANALYSIS_PROMPT = """
You are an experienced technical recruiter.

Analyze the following job description.

Extract ONLY the information explicitly mentioned.

Return ONLY valid JSON.

Schema:

{
    "job_title": "",
    "required_skills": [],
    "preferred_skills": [],
    "responsibilities": [],
    "experience": "",
    "education": "",
    "keywords": []
}

Job Description:

{job_description}
"""
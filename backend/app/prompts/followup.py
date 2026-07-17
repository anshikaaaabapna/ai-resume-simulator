RESUME_ANALYSIS_PROMPT = """
You are an expert technical recruiter.

Analyze the resume below.

Extract ONLY the information explicitly present in the resume.

Do not hallucinate or invent details.

Return ONLY valid JSON.

JSON Schema:

{
  "name": "",
  "email": "",
  "phone": "",
  "skills": [],
  "projects": [],
  "experience": [],
  "education": [],
  "certifications": [],
  "summary": ""
}

Resume:

{resume}
"""
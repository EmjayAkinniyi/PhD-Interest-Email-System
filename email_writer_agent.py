from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

def write_phd_email(research_data):
    """
    Use LangChain and OpenAI to write a personalized PhD interest email.
    """
    print("✍️ Writing personalized email...")
    
    # Load student information from environment
    load_dotenv()
    student_name = os.getenv("STUDENT_NAME", "[Your Name]")
    student_university = os.getenv("STUDENT_UNIVERSITY", "[Your University]")
    student_program = os.getenv("STUDENT_PROGRAM", "[Your Program]")
    student_interests = os.getenv("STUDENT_INTERESTS", "[Your Interests]")
    
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        max_tokens=500,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    template = """You are {student_name}, a {student_program} student at {student_university} with interests in {student_interests}.

Write a professional email to express interest in pursuing a PhD with this professor:

Professor Information:
- Name: {prof_name}
- Affiliation: {affiliation}
- Research Interests: {interests}
- Recent Papers/Research: {papers}

Write a compelling, personalized email that:
1. Introduces {student_name} and their background in {student_program}
2. Shows specific knowledge of the professor's research by mentioning their interests or papers
3. Explains how their research aligns with your interests in {student_interests}
4. Expresses genuine interest in pursuing PhD studies
5. Asks if they are accepting PhD students
6. Keeps it professional but warm, around 200-250 words

IMPORTANT: Write the email ONCE. Do not repeat paragraphs.

Write ONLY the email body starting with "Dear Dr. [LastName]," and ending with:

Warm regards,
{student_name}
{student_program}
{student_university}"""

    prompt = ChatPromptTemplate.from_template(template)
    
    interests_str = ", ".join(research_data.get("interests", []))
    papers_str = "\n".join([f"- {paper}" for paper in research_data.get("recent_papers", [])])
    
    chain = prompt | llm
    
    response = chain.invoke({
        "student_name": student_name,
        "student_university": student_university,
        "student_program": student_program,
        "student_interests": student_interests,
        "prof_name": research_data.get("name", "Dr. Michael Zhang"),
        "affiliation": research_data.get("affiliation", "Saint Mary's University"),
        "interests": interests_str,
        "papers": papers_str
    })
    
    email_body = response.content
    
    email_with_subject = {
        "subject": f"PhD Opportunity - Interest in {research_data.get('interests', ['your research'])[0] if research_data.get('interests') else 'your research'}",
        "body": email_body
    }
    
    print("✅ Email drafted successfully!")
    return email_with_subject
import spacy
from PyPDF2 import PdfReader
from fpdf import FPDF
import io

# Load spaCy model for NLP
try:
    nlp = spacy.load("en_core_web_sm")
except:
    # Fallback if model loading fails
    nlp = None

def get_college_recommendations(marks, preferences):
    colleges = [
        {"name": "IIT Bombay", "min_marks": 95, "field": "Engineering"},
        {"name": "Stanford University", "min_marks": 98, "field": "Engineering"},
        {"name": "IIM Ahmedabad", "min_marks": 92, "field": "Business"},
        {"name": "MIT", "min_marks": 97, "field": "Engineering"},
        {"name": "National University of Singapore", "min_marks": 90, "field": "Engineering"},
        {"name": "University of Oxford", "min_marks": 94, "field": "Business"},
        {"name": "Delhi Technological University", "min_marks": 85, "field": "Engineering"},
        {"name": "SRCC Delhi", "min_marks": 88, "field": "Business"}
    ]
    
    recommended = []
    for college in colleges:
        if marks >= college['min_marks'] and (college['field'] in preferences or not preferences):
            recommended.append(college['name'])
            
    if not recommended:
        return ["State University", "Local College"]
    return recommended

def generate_roadmap(career):
    roadmaps = {
        'Software Engineer': [
            "Month 1: Master Python/Java basics",
            "Month 2: Data Structures and Algorithms",
            "Month 3: Learn Web Frameworks (Django/React)",
            "Month 4: Build Portfolio Projects",
            "Month 5: Apply for Internships"
        ],
        'Data Scientist': [
            "Month 1: Learn Python & Pandas",
            "Month 2: Statistics & Probability",
            "Month 3: Machine Learning Algorithms",
            "Month 4: Deep Learning & NLP",
            "Month 5: Participate in Kaggle Competitions"
        ],
        'UI/UX Designer': [
            "Month 1: Design Principles & Color Theory",
            "Month 2: Master Figma/Adobe XD",
            "Month 3: User Research & Wireframing",
            "Month 4: Prototyping & Interaction Design",
            "Month 5: Create a Behance Portfolio"
        ],
        'Business Analyst': [
            "Month 1: Excel & SQL Basics",
            "Month 2: Data Visualization (Tableau/PowerBI)",
            "Month 3: Financial Modeling",
            "Month 4: Communication & Presentation Skills",
            "Month 5: Business Case Study Practice"
        ],
        'Technical Writer': [
            "Month 1: Writing Basics & Grammar",
            "Month 2: Documentation Tools (Markdown, DITA)",
            "Month 3: API Documentation",
            "Month 4: Learn Basic Coding (Python/HTML)",
            "Month 5: Build a Technical Blog"
        ]
    }
    return roadmaps.get(career, ["Explore online courses", "Build basic skills", "Network with professionals"])

def analyze_skill_gap(user_skills, target_career):
    industry_skills = {
        'Software Engineer': ['Python', 'Java', 'Data Structures', 'Algorithms', 'Git', 'SQL', 'Web Development'],
        'Data Scientist': ['Python', 'R', 'Statistics', 'Machine Learning', 'SQL', 'Data Visualization', 'Pandas'],
        'UI/UX Designer': ['Figma', 'Adobe XD', 'User Research', 'Wireframing', 'Prototyping', 'Color Theory', 'Typography'],
        'Business Analyst': ['Excel', 'SQL', 'Tableau', 'PowerBI', 'Financial Modeling', 'Agile', 'Communication'],
        'Technical Writer': ['Markdown', 'DITA', 'API Documentation', 'Grammar', 'HTML', 'CSS', 'XML']
    }
    
    required = industry_skills.get(target_career, [])
    user_skills_lower = [s.lower() for s in user_skills]
    
    missing = [skill for skill in required if skill.lower() not in user_skills_lower]
    matching = [skill for skill in required if skill.lower() in user_skills_lower]
    
    gap_percentage = (len(missing) / len(required)) * 100 if required else 0
    
    return {
        'missing': missing,
        'matching': matching,
        'gap_percentage': gap_percentage
    }

def parse_resume(file):
    text = ""
    try:
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    except Exception as e:
        return {"error": f"Failed to parse PDF: {str(e)}"}
    
    if not nlp:
        return {"error": "NLP model not loaded"}
        
    doc = nlp(text)
    
    # Extract potential skills (simple keyword matching for demo)
    all_known_skills = [
        'Python', 'Java', 'C++', 'JavaScript', 'SQL', 'React', 'Django', 
        'Machine Learning', 'Data Analysis', 'Figma', 'Tableau', 'Excel',
        'Communication', 'Leadership', 'Agile', 'Git', 'HTML', 'CSS'
    ]
    
    found_skills = []
    for skill in all_known_skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)
            
    # Extract entities like Names or Orgs (optional/demo)
    entities = [(ent.text, ent.label_) for ent in doc.ents if ent.label_ in ['PERSON', 'ORG']]
    
    return {
        "skills": list(set(found_skills)),
        "entities": entities[:5], # Top 5 entities
        "text_preview": text[:500] + "..."
    }

def get_xai_explanation(career_prediction, input_scores):
    explanations = {
        'Software Engineer': f"Your high Coding ({input_scores['coding_score']}) and Logical ({input_scores['logical_score']}) scores are key indicators for success in Software Engineering.",
        'Data Scientist': f"Your strong Math ({input_scores['math_score']}) and Coding ({input_scores['coding_score']}) background suggests you're well-suited for Data Science.",
        'UI/UX Designer': f"Your Design ({input_scores['design_score']}) and Communication ({input_scores['communication_score']}) scores stand out, aligning with UI/UX requirements.",
        'Business Analyst': f"A combination of Communication ({input_scores['communication_score']}) and Logical Reasoning ({input_scores['logical_score']}) makes you a great fit for Business Analysis.",
        'Technical Writer': f"Your Communication score ({input_scores['communication_score']}) combined with Technical background ({input_scores['coding_score']}) is ideal for Technical Writing."
    }
    return explanations.get(career_prediction, "Based on your balanced profile, this career path seems like a great fit.")

def calculate_resume_score(skills, text):
    score = 0
    # 1. Skills (Max 40)
    score += min(len(skills) * 5, 40)
    
    # 2. Keywords (Max 30)
    keywords = ['experience', 'projects', 'education', 'internship', 'certifications', 'award', 'university', 'college']
    keyword_count = sum(1 for kw in keywords if kw.lower() in text.lower())
    score += min(keyword_count * 5, 30)
    
    # 3. Structure & Formatting (Max 30 - simulated for demo)
    # Simple logic: check for common section headers
    headers = ['EDUCATION', 'EXPERIENCE', 'PROJECTS', 'SKILLS', 'SUMMARY', 'CERTIFICATIONS']
    header_count = sum(1 for h in headers if h in text.upper())
    score += min(header_count * 5, 30)
    
    return score

def get_career_mentor_advice(user_data, prompt):
    # Context-aware logic: if user has data, use it for advice
    context = ""
    if user_data.get('scores'):
        scores = user_data['scores']
        context += f"I see you have a Math score of {scores['math_score']}, Coding score of {scores['coding_score']}, and Communication score of {scores['communication_score']}. "
        
    if user_data.get('prediction'):
        context += f"Our AI predicted you'd be a great **{user_data['prediction']}**. "
        
    if user_data.get('resume_skills'):
        context += f"Based on your resume, you're skilled in: {', '.join(user_data['resume_skills'])}. "
        
    response = context + "Regarding your question: "
    prompt_lower = prompt.lower()
    if "skill" in prompt_lower:
        response += "To improve further, I recommend project-based learning. Since you're interested in this career, focus on building 2-3 strong portfolio projects."
    elif "career" in prompt_lower or "job" in prompt_lower:
        response += "The market for your predicted role is growing. You should network on LinkedIn and look for internships that align with your current strengths."
    else:
        response += "That's a great area to explore! Keep learning and stay curious."
        
    return response

def generate_pdf_report(user_data):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", 'B', 24)
    pdf.set_text_color(78, 115, 223) # Professional Blue
    pdf.cell(200, 20, "CareerIntel AI Report", ln=True, align='C')
    pdf.ln(10)
    
    # Subtitle
    pdf.set_font("Arial", 'I', 12)
    pdf.set_text_color(128, 128, 128)
    pdf.cell(200, 10, "Personalized Career Intelligence Analysis", ln=True, align='C')
    pdf.ln(10)
    
    # Section: Career Prediction
    pdf.set_font("Arial", 'B', 16)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(200, 10, "1. Career Prediction Analysis", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.cell(200, 10, f"Recommended Career: {user_data.get('prediction', 'N/A')}", ln=True)
    pdf.cell(200, 10, f"Confidence Score: {user_data.get('confidence', 0):.1f}%", ln=True)
    pdf.cell(200, 10, f"AI Risk Level: {user_data.get('risk', 'N/A')}", ln=True)
    pdf.ln(5)
    
    # Section: Resume Analysis
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, "2. Resume & Skill Profile", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.cell(200, 10, f"ATS Resume Score: {user_data.get('resume_score', 0)}/100", ln=True)
    pdf.multi_cell(0, 10, f"Identified Skills: {', '.join(user_data.get('resume_skills', []))}")
    pdf.ln(5)
    
    # Section: AI Insights
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, "3. AI Mentor Insights", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, f"Summary: Based on your current profile, the system recommends focusing on building specialized projects in {user_data.get('prediction', 'your field')}. Improving core technical scores could significantly reduce career transition risks.")
    
    # Footer
    pdf.ln(20)
    pdf.set_font("Arial", 'I', 10)
    pdf.cell(200, 10, "Generated by CareerIntel AI Decision Support System", align='C')
    
    return pdf.output(dest='S').encode('latin-1')

def get_risk_indicator(prediction, probs, classes, input_scores):
    # Calculate risk based on confidence and specific score weaknesses
    conf = max(probs) * 100
    
    risk_level = "Low"
    reason = "Strong alignment with skills."
    
    if conf < 60:
        risk_level = "High"
        reason = "Multiple potential career paths detected; profile is too general."
    elif conf < 75:
        risk_level = "Medium"
        reason = "Moderate alignment; specific skill gaps identified."
        
    # Check for specific score risks
    if prediction == 'Software Engineer' and input_scores['coding_score'] < 60:
        risk_level = "High"
        reason = "High risk due to below-average coding proficiency."
    elif prediction == 'Data Scientist' and input_scores['math_score'] < 60:
        risk_level = "High"
        reason = "Risk identified due to weak mathematical foundation."
        
    return risk_level, reason

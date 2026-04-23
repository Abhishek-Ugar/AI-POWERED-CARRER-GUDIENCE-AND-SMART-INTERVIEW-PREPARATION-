import PyPDF2

def analyze_resume(file_path):
    text = ""
    pdf = PyPDF2.PdfReader(file_path)

    for page in pdf.pages:
        text += page.extract_text()

    skills = []

    if "python" not in text.lower():
        skills.append("Add Python")

    if "machine learning" not in text.lower():
        skills.append("Add Machine Learning")

    if "sql" not in text.lower():
        skills.append("Add SQL")

    return skills
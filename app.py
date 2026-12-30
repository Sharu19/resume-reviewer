import os
import gradio as gr
from groq import Groq
from pypdf import PdfReader

ROLES = ["Data analyst intern", "Python developer intern",
         "UI design intern"]
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def review_pdf(file, role):
    if not file:
        return "Please upload a PDF."
    pages = PdfReader(file).pages
    resume = "\n".join(p.extract_text() or "" for p in pages)
    prompt = f"Review this resume for the role of {role}."
    prompt += " Give one strength and one improvement."
    prompt += " Add one question an interviewer may ask."
    prompt += " Use only facts from the resume. Use plain text."
    reply = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user",
                   "content": prompt + "\n\n" + resume}])
    return reply.choices[0].message.content

app = gr.Interface(
    fn=review_pdf,
    inputs=[gr.File(label="Resume PDF", file_types=[".pdf"],
                    type="filepath"),
            gr.Dropdown(ROLES, value=ROLES[0], label="Role")],
    outputs=gr.Textbox(label="Feedback", lines=12),
    title="Resume Reviewer")

app.launch()

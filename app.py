import gradio as gr
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generateblog(title, audience, length, key_points):
    # Check if API key is set
    if not os.getenv("OPENAI_API_KEY"):
        return "⚠️ **Hata:** OPENAI_API_KEY ayarlanmamış. Lütfen `.env` dosyasına API key'inizi ekleyin."
    
    prompt = f"""You are a senior technical blog writer.
Write a well-structured technical blog post with the following details:

Title: {title}
Target audience: {audience}
Length: {length}
Key points to cover: {key_points}

Requirements:
- Use clear headings with markdown formatting
- Include code examples where appropriate
- Keep the tone informative and professional
- Avoid marketing language
- Use bullet points for lists

Write the complete blog post in markdown format:"""

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a senior technical blog writer who creates well-structured, informative blog posts."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=2000,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ **Hata:** {str(e)}"


interface = gr.Interface(
    fn=generateblog,
    inputs=[
        gr.Textbox(label="Blog Title", placeholder="e.g. Introduction to Cloud Computing"),
        gr.Dropdown(
            ["Beginner", "Intermediate", "Advanced"],
            value="Intermediate",
            label="Target Audience"
        ),
        gr.Radio(
            ["Short (500 words)", "Medium (800 words)", "Long (1200+ words)"],
            value="Medium (800 words)",
            label="Blog Length"
        ),
        gr.Textbox(
            lines=4,
            label="Key Points (optional)",
            placeholder="e.g. transformer architecture, self-attention, use cases"
        )
    ],
    outputs=gr.Markdown(label="Generated Blog Post"),
    title="AI Technical Blog Generator",
    description="Generate structured technical blog posts using OpenAI GPT-3.5 Turbo."
)

if __name__ == "__main__":
    interface.launch()
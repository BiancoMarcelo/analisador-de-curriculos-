from google import genai
import PyPDF2
import os
from dotenv import load_dotenv

load_dotenv()
minha_chave = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=minha_chave)
MODEL_ID = "gemini-2.0-flash"

def extrair_cv_pdf(caminho_pdf):
    with open(caminho_pdf, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        texto = ""
        for page in reader.pages:
            texto += page.extract_text()
    return texto

def avaliar_curriculo(texto_curriculo, nome_arquivo):
    with open('ai_agent/style_manual/rules_doc.txt', 'r', encoding='utf-8') as f:
        manual_referencia = f.read()

    prompt = f"""
    Use este MANUAL como base de estilo: {manual_referencia}
    
    Agora, analise este curriculo:
    {texto_curriculo}
    
    retorne em português, neste formato:
    Nota: X/100
    Pontos fortes: ...
    Pontos a melhorar: ...
    """

    resposta = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    print(resposta.text)

os.makedirs("curriculos", exist_ok=True)

pasta = "curriculos"
arquivos_pdf = [f for f in os.listdir(pasta) if f.endswith(".pdf")]

if not arquivos_pdf:
    print("Nenhum arquivo encontrado na pasta 'curriculos'")
else:
    for arquivo in arquivos_pdf:
        caminho_completo = os.path.join(pasta, arquivo)
        texto = extrair_cv_pdf(caminho_completo)
        avaliar_curriculo(texto, arquivo)
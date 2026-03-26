import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=api_key)

try:
    models = list(genai.list_models())
    available = [m.name for m in models if 'generateContent' in m.supported_generation_methods]
    print('AVAILABLE MODELS FOR TEXT GENERATION:')
    for a in available:
        print(a)
    if not available:
        print("NO TEXT MODELS FOUND. THE API KEY MIGHT BE RESTRICTED OR FROM ANOTHER SERVICE.")
except Exception as e:
    print('ERROR:', e)

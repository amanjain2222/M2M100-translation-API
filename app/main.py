from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
import torch
from fastapi.middleware.cors import CORSMiddleware
# Initialize FastAPI app
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows requests from all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# Load the M2M100 model and tokenizer
model_name = "facebook/m2m100_418M"
tokenizer = M2M100Tokenizer.from_pretrained(model_name)
model = M2M100ForConditionalGeneration.from_pretrained(model_name)

# Move the model to the appropriate device (CPU or GPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

# Define the request body schema
class TranslationRequest(BaseModel):
    text: str
    source_lang: str  # Source language code (e.g., "en" for English)
    target_lang: str  # Target language code (e.g., "fr" for French)

# Define the response body schema
class TranslationResponse(BaseModel):
    translation: str

# Translation endpoint
@app.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    try:
        # Set the source and target languages in the tokenizer
        tokenizer.src_lang = request.source_lang

        # Tokenize the input text
        inputs = tokenizer(request.text, return_tensors="pt").to(device)

        # Generate translation
        outputs = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.get_lang_id(request.target_lang)
        )

        # Decode the output tokens to text
        translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
        return {"translation": translation}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Root endpoint
@app.get("/")
async def root():
    return {"message": "M2M100 Translation API is running!"}
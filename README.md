# M2M100 Translation API

A FastAPI-based multilingual translation service powered by Facebook's M2M100 transformer model. This API provides real-time translation between 100+ languages using state-of-the-art neural machine translation.

## Features

- 🌐 **Multilingual Support**: Translate between 100+ languages
- ⚡ **Fast API**: Built with FastAPI for high performance
- 🐳 **Docker Ready**: Containerized for easy deployment
- 🚀 **GPU Support**: Automatically uses GPU when available
- 📝 **Auto Documentation**: Interactive API docs with Swagger UI
- 🔄 **CORS Enabled**: Ready for frontend integration

## Supported Languages

The M2M100 model supports translation between many languages including:
- English (en), Spanish (es), French (fr), German (de)
- Chinese (zh), Japanese (ja), Korean (ko)
- Arabic (ar), Hindi (hi), Portuguese (pt)
- Russian (ru), Italian (it), Dutch (nl)
- And many more...

For a complete list of supported language codes, refer to the [M2M100 documentation](https://huggingface.co/facebook/m2m100_418M).

## Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd translation
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the API**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

### Local Development

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## API Usage

### Translation Endpoint

**POST** `/translate`

**Request Body:**
```json
{
  "text": "Hello, how are you?",
  "source_lang": "en",
  "target_lang": "es"
}
```

**Response:**
```json
{
  "translation": "Hola, ¿cómo estás?"
}
```

### Example using cURL

```bash
curl -X POST "http://localhost:8000/translate" \
     -H "Content-Type: application/json" \
     -d '{
       "text": "Hello, world!",
       "source_lang": "en",
       "target_lang": "fr"
     }'
```

### Example using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/translate",
    json={
        "text": "Good morning!",
        "source_lang": "en",
        "target_lang": "de"
    }
)

print(response.json())
# Output: {"translation": "Guten Morgen!"}
```

### Example using JavaScript

```javascript
const response = await fetch('http://localhost:8000/translate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: 'Thank you very much!',
    source_lang: 'en',
    target_lang: 'ja'
  })
});

const result = await response.json();
console.log(result.translation); // ありがとうございます！
```

## Project Structure

```
translation/
├── app/
│   └── main.py          # FastAPI application
├── docker-compose.yml   # Docker Compose configuration
├── Dockerfile          # Docker image definition
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Configuration

### Environment Variables

- `MODEL_NAME`: HuggingFace model identifier (default: `facebook/m2m100_418M`)

### Model Information

This API uses the M2M100 418M parameter model, which provides a good balance between translation quality and inference speed. For better quality at the cost of slower inference, you can modify the `MODEL_NAME` to use the larger variants:

- `facebook/m2m100_1.2B` (1.2B parameters)
- `facebook/m2m100_12B` (12B parameters)

## Performance Considerations

- **First Request**: Initial model loading may take a few seconds
- **GPU Acceleration**: Automatically detects and uses CUDA if available
- **Model Caching**: The Docker image pre-downloads the model for faster startup
- **Memory Usage**: Approximately 2GB RAM for the 418M model

## Development

### Adding New Features

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Running Tests

```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## Troubleshooting

### Common Issues

1. **Out of Memory**: Try using a smaller model or increase available RAM
2. **Slow First Request**: The model needs to be loaded into memory on first use
3. **CUDA Errors**: Ensure compatible PyTorch and CUDA versions

### Logs

Check container logs for debugging:
```bash
docker-compose logs translation-api
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- [Facebook Research](https://github.com/pytorch/fairseq/tree/master/examples/m2m_100) for the M2M100 model
- [Hugging Face](https://huggingface.co/) for the transformers library
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
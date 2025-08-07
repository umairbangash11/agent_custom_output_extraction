# custom-output-extraction

A Python project demonstrating how to build a custom output extraction pipeline using the `openai-agents` library, with a focus on extracting clean JSON from agent tool outputs. This example uses a weather agent and a triage agent, and integrates with the Gemini API.

## Features

- **Custom Output Extraction:** Extracts and parses JSON from agent tool outputs, even if embedded in markdown.
- **Weather Agent Example:** Simple tool to simulate weather data retrieval.
- **Gemini API Integration:** Uses Gemini as the LLM backend via OpenAI-compatible API.
- **Async Execution:** Fully asynchronous pipeline for agent execution and output extraction.

## Requirements

- Python 3.12+
- [openai-agents](https://pypi.org/project/openai-agents/) >= 0.2.4
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd custom_output_extraction
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   Or, if using `pyproject.toml`:
   ```bash
   pip install .
   ```

3. **Set up environment variables:**
   - Create a `.env` file in the project root with your Gemini API key:
     ```
     GEMINI_API_KEY=your_gemini_api_key_here
     ```

## Usage

Run the main script:

```bash
python main.py
```

This will:
- Use the triage agent to request weather information for Lahore.
- Extract and print the final parsed JSON output.

**Example output:**
```
✅ Final Parsed JSON:
{'city': 'Lahore', 'forecast': 'sunny'}
```

## Project Structure

- `main.py` — Main script containing agent definitions, custom output extraction logic, and the entry point.
- `pyproject.toml` — Project metadata and dependencies.

## Custom Output Extraction

The core logic for extracting JSON from agent tool outputs is in `extract_json_from_markdown`. It:
- Handles both raw JSON and JSON embedded in markdown code blocks.
- Returns the first valid JSON found in the tool outputs.

## Notes

- The weather agent is a stub for demonstration. Replace with real API calls as needed.
- Ensure your Gemini API key is valid and has access to the required endpoints.

## License

MIT (or specify your license here)

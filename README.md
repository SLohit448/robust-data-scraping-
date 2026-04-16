# Review Scraper & AI Analyzer

## Project Description
A robust Python application that scrapes customer reviews from a provided product URL, cleans the text, and analyzes each review using an OpenAI-compatible LLM to generate a concise summary and determine sentiment (Positive/Negative/Neutral). The output is strictly formatted and saved to a CSV file.

## Features
- Scrapes reviews and metadata (text, rating, author, date) via `requests` and `BeautifulSoup`.
- Robust data preprocessing to remove HTML tags, extra whitespace, and invalid characters.
- Uses OpenAI LLM API to process review context.
- Exports structured data (including generated summary and sentiment) to a CSV file.
- Handles standard connection/API errors gracefully with logging.

## Installation Steps
1. Clone or download this project folder.
2. Install the necessary requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your API key:
   - Rename `.env.example` to `.env`.
   - Edit the `.env` file and insert your actual `OPENAI_API_KEY`.

## How to Run

Execute the main script via terminal:
```bash
python main.py
```
When prompted, enter a valid target URL exactly starting with `http://` or `https://`.

**Example product URL used:**
*(For a generic structure testing)* `https://example-e-commerce-site.com/product/123/reviews`

### Output Example (CSV structure)
The resulting `reviews_output.csv` will contain:

| Review text | Rating | Author | Date | LLM summary | Sentiment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| This product exceeded my expectations... | 5 stars | John Doe | 2023-10-12 | Highly recommended item... | Positive |
| Broke after two days of use. not good. | 1 star | Jane S. | 2023-11-01 | Product broke quickly. | Negative |

## Design Decisions
- **Modularity:** Logic split across domain-specific files (`scraper.py` for web scraping, `preprocess.py` for cleaning, `llm.py` for AI inferencing).
- **Graceful degradation:** If specific review parts (like the author) are missing in the HTML, safe fallbacks are assigned ("Anonymous").
- **LLM Context limit safety:** Arbitrary long reviews string lengths are safely truncated.

## Limitations
- **Scraping Restrictions:** Modern sites often block automated scraping (HTTP 403, captchas, rate limiting). This scraper uses basic headers to bypass simple checks. Cloudflare/Bot protection will block standard `requests` and require advanced tools (Selenium, Playwright).
- **Generic Parsing:** Different websites use entirely different CSS layouts. The scraper implements a generic `regex`-based lookup.

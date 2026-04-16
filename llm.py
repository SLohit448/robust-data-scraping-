import os
import time
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv
from utils import logger
from preprocess import truncate_text

# Load environment variables from .env file
load_dotenv()

def process_reviews(reviews):
    """
    Uses an OpenAI-compatible LLM API to generate a summary and sentiment for each review.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        logger.warning("OpenAI API Key not properly configured. Running in DEMO MODE.")
        # Return reviews with realistic mock LLM data
        import random
        for r in reviews:
            text = str(r.get('Review text', ''))
            is_positive = any(word in text.lower() for word in ['good', 'great', 'excellent', 'amazing', 'love', 'best'])
            is_negative = any(word in text.lower() for word in ['bad', 'terrible', 'worst', 'awful', 'hate', 'poor'])
            
            if is_positive and not is_negative:
                sentiment = 'Positive'
                summary = 'The reviewer highly recommends this product.'
            elif is_negative:
                sentiment = 'Negative'
                summary = 'The reviewer was disappointed with their experience.'
            else:
                sentiment = 'Neutral'
                summary = 'The reviewer shared general feedback about the product.'
                
            # If review is very short, make the summary reflect that
            if len(text) < 20: summary = "A very brief comment about the product."
                
            r['LLM summary'] = f"[DEMO] {summary}"
            r['Sentiment'] = sentiment
        return reviews
        
    client = OpenAI(api_key=api_key)
    
    for i, review in enumerate(reviews):
        text = review.get('Review text', '')
        if not text:
            review['LLM summary'] = ''
            review['Sentiment'] = 'Neutral'
            continue
            
        safe_text = truncate_text(text)
        
        try:
            logger.info(f"LLM API call for review {i + 1}/{len(reviews)}...")
            prompt = (
                "Summarize this review concisely and determine its sentiment (Positive, Negative, or Neutral).\n"
                "Provide the output in exactly this format:\n"
                "Summary: [summary here]\n"
                "Sentiment: [sentiment here]\n\n"
                f"Review:\n{safe_text}"
            )
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo", # Change this to the appropriate compatible model name if not using OpenAI directly
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100,
                temperature=0.3
            )
            
            output = response.choices[0].message.content.strip()
            
            summary = output
            sentiment = "Neutral"
            
            # Simple text parsing
            for line in output.split('\n'):
                if line.startswith("Summary:"): 
                    summary = line.replace("Summary:", "").strip()
                elif line.startswith("Sentiment:"): 
                    sentiment = line.replace("Sentiment:", "").strip()
                    
            review['LLM summary'] = summary
            review['Sentiment'] = sentiment
            
            # Rate limiting logic (delay between calls)
            time.sleep(0.5)
            
        except OpenAIError as e:
            logger.error(f"OpenAI API error on review {i+1}: {e}")
            review['LLM summary'] = 'API Error'
            review['Sentiment'] = 'Error'
        except Exception as e:
            logger.error(f"Unexpected error calling LLM API on review {i+1}: {e}")
            review['LLM summary'] = 'Unknown Error'
            review['Sentiment'] = 'Error'
            
    return reviews

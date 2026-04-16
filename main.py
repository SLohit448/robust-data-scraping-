import sys
from scraper import scrape_reviews
from llm import process_reviews
from utils import save_to_csv, logger

def is_valid_url(url):
    return url.startswith("http://") or url.startswith("https://")

def main():
    print("="*50)
    print(" Product Review Scraper & Analyzer ")
    print("="*50)
    
    # Accept product URL via terminal input
    try:
        url = input("\nEnter product URL: ").strip()
    except EOFError:
        print("\nExiting.")
        sys.exit(0)
    
    # Validate the URL format
    if not is_valid_url(url):
        logger.error("Invalid URL format. Must start with 'http://' or 'https://'")
        sys.exit(1)
        
    print("\n--- Phase 1: Scraping Reviews ---")
    # Where scraping happens
    reviews = scrape_reviews(url, max_reviews=15)
    
    if not reviews:
        logger.warning("No reviews were found. The scraper might not be compatible with this specific site's layout or it blocks scraping.")
        sys.exit(0)
        
    print("\n--- Phase 2: AI Analysis ---")
    # Where LLM is called
    processed_reviews = process_reviews(reviews)
    
    print("\n--- Phase 3: Storage ---")
    # Where output is saved
    output_filename = "reviews_output.csv"
    save_to_csv(processed_reviews, output_filename)
    
    print(f"\nDone! Results saved to '{output_filename}'.")

if __name__ == "__main__":
    main()

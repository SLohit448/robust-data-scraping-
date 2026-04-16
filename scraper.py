import re
import requests
from bs4 import BeautifulSoup
from utils import logger
from preprocess import clean_text

def scrape_reviews(url, max_reviews=15):
    """
    Takes a product URL as input, scrapes customer reviews and metadata.
    Handles missing elements gracefully.
    """
    logger.info(f"Starting to scrape: {url}")
    # Add headers (User-Agent) to avoid blocking
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logger.error(f"Network error while fetching URL: {e}")
        return []
        
    try:
        soup = BeautifulSoup(response.content, 'html.parser')
    except Exception as e:
        logger.error(f"Parsing error: {e}")
        return []

    reviews = []
    
    # Generic approach to find review blocks
    # Look for common class name patterns or data-hooks used by major e-commerce platforms
    review_blocks = soup.find_all('div', attrs={'data-hook': 'review'})
    if not review_blocks:
        review_blocks = soup.find_all('div', class_=re.compile(r'review(-container)?|comment|lister-item|feedback|ipc-list-card', re.I))
        
    for block in review_blocks:
        # Extract Review text
        text_elem = block.find('span', attrs={'data-hook': 'review-body'}) or block.find(class_=re.compile(r'text|content|body|description|review-text|ipc-html-content', re.I))
        
        # If no specific container is found, try to grab the whole block's text as a last resort, but carefully
        if not text_elem:
            p_tags = block.find_all('p')
            if p_tags:
                review_text = " ".join([p.get_text() for p in p_tags])
            else:
                review_text = ""
        else:
            review_text = text_elem.get_text(separator=" ", strip=True)
            
        review_text = clean_text(review_text)
        
        # We only want to append valid reviews
        if not review_text or len(review_text) < 5:
            continue
            
        # Extract Rating
        rating_elem = block.find('i', attrs={'data-hook': 'review-star-rating'}) or block.find(class_=re.compile(r'rating|star|score|ipc-rating-star', re.I))
        rating = clean_text(rating_elem.get_text(strip=True) if rating_elem else "N/A")
        
        # Extract Author name
        author_elem = block.find('span', class_='a-profile-name') or block.find(class_=re.compile(r'author|user|name|display-name', re.I))
        author = clean_text(author_elem.get_text(strip=True) if author_elem else "Anonymous")
        
        # Extract Review date
        date_elem = block.find('span', attrs={'data-hook': 'review-date'}) or block.find(class_=re.compile(r'date|time|timestamp', re.I))
        date = clean_text(date_elem.get_text(strip=True) if date_elem else "Unknown")
        
        reviews.append({
            'Review text': review_text,
            'Rating': rating,
            'Author': author,
            'Date': date
        })
        
        if len(reviews) >= max_reviews:
            break
            
    logger.info(f"Successfully scraped {len(reviews)} reviews.")
    return reviews

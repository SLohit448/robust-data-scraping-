import pandas as pd
import logging

def setup_logger():
    """Configure and return a standard logger."""
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)

logger = setup_logger()

def save_to_csv(data, filename="output.csv"):
    """
    Store results in a Pandas DataFrame and export to CSV.
    Include columns: Review text, Rating, Author, Date, LLM summary, Sentiment.
    """
    if not data:
        logger.warning("No data to save.")
        return
    
    df = pd.DataFrame(data)
    # Reorder columns if all exist, otherwise save whatever we have
    expected_cols = ['Review text', 'Rating', 'Author', 'Date', 'LLM summary', 'Sentiment']
    cols_to_use = [col for col in expected_cols if col in df.columns] + [col for col in df.columns if col not in expected_cols]
    df = df[cols_to_use]
    
    df.to_csv(filename, index=False, encoding='utf-8')
    logger.info(f"Data successfully saved to {filename}")

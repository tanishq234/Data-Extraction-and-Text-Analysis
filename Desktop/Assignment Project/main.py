import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
import os
import logging
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TextAnalyzer:
    def __init__(self):
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
        
        self.stop_words = self.load_stop_words()
        
        self.positive_words = self.load_sentiment_words('positive')
        self.negative_words = self.load_sentiment_words('negative')
    
    def load_stop_words(self):
        """Load all stop words from various categories"""
        stop_words = set()
        
        generic_stops = ['about', 'above', 'after', 'again', 'all', 'am', 'an', 'and', 'any', 
                        'are', 'as', 'at', 'be', 'because', 'been', 'before', 'being', 'below',
                        'between', 'both', 'but', 'by', 'can', 'did', 'do', 'does', 'doing',
                        'down', 'during', 'each', 'few', 'for', 'from', 'further', 'had', 'has',
                        'have', 'having', 'he', 'her', 'here', 'hers', 'herself', 'him', 'himself',
                        'his', 'how', 'if', 'in', 'into', 'is', 'it', 'its', 'itself', 'just', 'me',
                        'more', 'most', 'my', 'myself', 'no', 'nor', 'not', 'now', 'of', 'off', 'on',
                        'once', 'only', 'or', 'other', 'our', 'ours', 'ourselves', 'out', 'over', 'own',
                        'same', 'she', 'should', 'so', 'some', 'such', 'than', 'that', 'the', 'their',
                        'theirs', 'them', 'themselves', 'then', 'there', 'these', 'they', 'this', 'those',
                        'through', 'to', 'too', 'under', 'until', 'up', 'very', 'was', 'we', 'were',
                        'what', 'when', 'where', 'which', 'while', 'who', 'whom', 'why', 'with', 'you',
                        'your', 'yours', 'yourself', 'yourselves']
        
        stop_words.update(generic_stops)
        
        auditor_stops = ['ernst', 'young', 'deloitte', 'touche', 'kpmg', 'pricewaterhousecoopers', 
                        'pricewaterhouse', 'coopers']
        stop_words.update(auditor_stops)
        
        return stop_words
    
    def load_sentiment_words(self, sentiment_type):
        """Load positive or negative words"""
        if sentiment_type == 'positive':
            words = ['good', 'positive', 'excellent', 'great', 'amazing', 'wonderful', 'fantastic',
                    'outstanding', 'superior', 'best', 'better', 'perfect', 'brilliant', 'exceptional',
                    'extraordinary', 'magnificent', 'marvelous', 'superb', 'terrific', 'tremendous',
                    'success', 'successful', 'growth', 'profit', 'gain', 'increase', 'benefit',
                    'advantage', 'improvement', 'achieve', 'accomplish', 'win', 'strong', 'high']
        else: 
            words = ['bad', 'negative', 'poor', 'terrible', 'awful', 'horrible', 'worst', 'worse',
                    'inferior', 'fail', 'failure', 'loss', 'lose', 'decline', 'decrease', 'risk',
                    'threat', 'problem', 'issue', 'concern', 'weak', 'low', 'difficult', 'challenge',
                    'crisis', 'danger', 'harm', 'damage', 'wrong', 'error', 'mistake']
        
        return set(words)
    
    def clean_text(self, text):
        """Clean and tokenize text"""
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = text.lower()
        tokens = word_tokenize(text)
        tokens = [word for word in tokens if word not in self.stop_words and len(word) > 2]
        return tokens
    
    def count_syllables(self, word):
        """Count syllables in a word"""
        word = word.lower()
        vowels = 'aeiouy'
        syllable_count = 0
        previous_was_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not previous_was_vowel:
                syllable_count += 1
            previous_was_vowel = is_vowel
        
        if word.endswith('e'):
            syllable_count -= 1
        if word.endswith('le') and len(word) > 2 and word[-3] not in vowels:
            syllable_count += 1
        if syllable_count == 0:
            syllable_count = 1
            
        return syllable_count
    
    def analyze_text(self, text):
        """Perform complete text analysis"""
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        cleaned_tokens = self.clean_text(text)
        
        total_words = len([word for word in words if word.isalpha()])
        total_sentences = len(sentences)
        
        positive_score = sum(1 for word in cleaned_tokens if word in self.positive_words)
        negative_score = sum(1 for word in cleaned_tokens if word in self.negative_words)
        
        polarity_score = (positive_score - negative_score) / ((positive_score + negative_score) + 0.000001)
        subjectivity_score = (positive_score + negative_score) / (len(cleaned_tokens) + 0.000001)
        
        avg_sentence_length = total_words / (total_sentences + 0.000001)
        
        complex_words = [word for word in cleaned_tokens if self.count_syllables(word) > 2]
        complex_word_count = len(complex_words)
        percentage_complex_words = complex_word_count / (total_words + 0.000001)
        
        fog_index = 0.4 * (avg_sentence_length + percentage_complex_words)
        
        syllable_count = sum(self.count_syllables(word) for word in cleaned_tokens)
        avg_syllables_per_word = syllable_count / (len(cleaned_tokens) + 0.000001)
        
        personal_pronouns = len(re.findall(r'\b(I|we|my|ours|us)\b', text, re.IGNORECASE))

        personal_pronouns -= len(re.findall(r'\bUS\b', text))
        

        total_characters = sum(len(word) for word in cleaned_tokens)
        avg_word_length = total_characters / (len(cleaned_tokens) + 0.000001)
        
        return {
            'POSITIVE SCORE': positive_score,
            'NEGATIVE SCORE': negative_score,
            'POLARITY SCORE': round(polarity_score, 4),
            'SUBJECTIVITY SCORE': round(subjectivity_score, 4),
            'AVG SENTENCE LENGTH': round(avg_sentence_length, 2),
            'PERCENTAGE OF COMPLEX WORDS': round(percentage_complex_words * 100, 2),
            'FOG INDEX': round(fog_index, 2),
            'AVG NUMBER OF WORDS PER SENTENCE': round(avg_sentence_length, 2),
            'COMPLEX WORD COUNT': complex_word_count,
            'WORD COUNT': len(cleaned_tokens),
            'SYLLABLE PER WORD': round(avg_syllables_per_word, 2),
            'PERSONAL PRONOUNS': max(0, personal_pronouns),
            'AVG WORD LENGTH': round(avg_word_length, 2)
        }


class WebScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.max_retries = 3
    
    def extract_article(self, url):
        """Extract article title and text from URL with retry logic"""
        for attempt in range(self.max_retries):
            try:
                logging.info(f"Attempt {attempt + 1}/{self.max_retries} for {url}")
                response = requests.get(url, headers=self.headers, timeout=30)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                for script in soup(["script", "style", "nav", "footer", "header"]):
                    script.decompose()
                
                title = soup.find('h1')
                title_text = title.get_text().strip() if title else ''
                
                article_body = soup.find('article') or soup.find('div', class_=re.compile('content|article|post'))
                
                if article_body:
                    paragraphs = article_body.find_all('p')
                else:
                    paragraphs = soup.find_all('p')
                
                article_text = ' '.join([p.get_text().strip() for p in paragraphs])
                
                full_text = f"{title_text}\n\n{article_text}"
                
                return full_text.strip()
            
            except requests.Timeout:
                logging.warning(f"Timeout on attempt {attempt + 1}/{self.max_retries} for {url}")
                if attempt == self.max_retries - 1:
                    logging.error(f"Failed after {self.max_retries} attempts: {url}")
                    return None
                time.sleep(2) 
            
            except Exception as e:
                logging.error(f"Error extracting article from {url}: {str(e)}")
                return None
        
        return None
    
    def save_article(self, url_id, text, output_dir='extracted_articles'):
        """Save extracted article to text file"""
        os.makedirs(output_dir, exist_ok=True)
        filename = os.path.join(output_dir, f"{url_id}.txt")
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            logging.info(f"Saved article: {filename}")
            return True
        except Exception as e:
            logging.error(f"Error saving article {url_id}: {str(e)}")
            return False


def main():
    """Main execution function"""
    scraper = WebScraper()
    analyzer = TextAnalyzer()
    
    try:
        if os.path.exists('Input.xlsx'):
            logging.info("Reading Input.xlsx...")
            input_df = pd.read_excel('Input.xlsx')
            logging.info(f"Found {len(input_df)} URLs to process")
        else:
            logging.warning("Input.xlsx not found. Using sample data.")
            logging.info("To create Input.xlsx, run: python create_input_file.py")
            
            sample_data = {
                'URL_ID': ['URL_1', 'URL_2'],
                'URL': [
                    'https://insights.blackcoffer.com/ai-in-healthcare/',
                    'https://insights.blackcoffer.com/rise-of-cybercrime/'
                ]
            }
            input_df = pd.DataFrame(sample_data)
    
    except Exception as e:
        logging.error(f"Error reading Input.xlsx: {str(e)}")
        return
    

    results = []
    
    for idx, row in input_df.iterrows():
        url_id = row['URL_ID']
        url = row['URL']
        
        logging.info(f"Processing {url_id}: {url}")
        
        article_text = scraper.extract_article(url)
        
        if article_text:
            scraper.save_article(url_id, article_text)
            
            analysis_results = analyzer.analyze_text(article_text)
            
            result = {'URL_ID': url_id, 'URL': url}
            result.update(analysis_results)
            results.append(result)
        else:
            logging.warning(f"Failed to extract article from {url}")
    
    output_df = pd.DataFrame(results)
    
    output_df.to_excel('Output_Data.xlsx', index=False)
    logging.info("Analysis complete! Output saved to Output_Data.xlsx")
    
    print("\n" + "="*80)
    print("TEXT ANALYSIS RESULTS")
    print("="*80)
    print(output_df.to_string(index=False))
    print("="*80)


if __name__ == "__main__":
    main()
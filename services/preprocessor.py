import spacy
import re
import string

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

def clean_text(text: str) -> str:
    """Remove extra whitespace, special characters, URLs, emails"""
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    # Remove emails
    text = re.sub(r'\S+@\S+', '', text)
    # Remove phone numbers
    text = re.sub(r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep letters, numbers, spaces
    text = re.sub(r'[^\w\s\.\,\+\#\/]', ' ', text)
    return text.strip()

def tokenize(text: str) -> list:
    """Tokenize text into words using spaCy"""
    doc = nlp(text.lower())
    tokens = [token.text for token in doc if not token.is_space]
    return tokens

def remove_stopwords(tokens: list) -> list:
    """Remove stopwords from token list"""
    doc = nlp(" ".join(tokens))
    filtered = [token.text for token in doc if not token.is_stop]
    return filtered

def lemmatize(tokens: list) -> list:
    """Reduce words to their base form"""
    doc = nlp(" ".join(tokens))
    lemmas = [token.lemma_ for token in doc]
    return lemmas

def extract_sentences(text: str) -> list:
    """Split text into sentences"""
    doc = nlp(text)
    sentences = [sent.text.strip() for sent in doc.sents]
    return sentences

def preprocess(text: str) -> dict:
    """Full preprocessing pipeline"""
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    tokens_no_stop = remove_stopwords(tokens)
    lemmas = lemmatize(tokens_no_stop)
    sentences = extract_sentences(cleaned)

    return {
        "cleaned_text": cleaned,
        "tokens": tokens,
        "tokens_without_stopwords": tokens_no_stop,
        "lemmas": lemmas,
        "sentences": sentences,
        "total_tokens": len(tokens),
        "total_sentences": len(sentences)
    }
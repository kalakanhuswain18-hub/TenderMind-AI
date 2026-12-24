
import re
from pathlib import Path
import nltk
from nltk.tokenize import wordpunct_tokenize
from nltk.corpus import stopwords
import spacy
nlp=spacy.load('en_core_web_sm')


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "tender_extracted.txt"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "tender_cleaned.txt"


def clean_text(text: str) -> str:

    # 1. Convert text into lowercase
    text = text.lower()
    # 2. Remove page markers
    text = re.sub(r"--- page \d+ ---", " ", text)
    # 3. Remove special characters and punctuation
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    # 4. Remove extra spaces and newlines
    text = re.sub(r"\s+", " ", text).strip()

    return text


def preprocess_tender():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )
    raw_text = INPUT_FILE.read_text(encoding="utf-8")
    cleaned_text = clean_text(raw_text)
    tokens = tokenize_text(cleaned_text)
    print("\nTotal Tokens:", len(tokens))
    print("\nFirst 30 Tokens:")
    print(tokens[:30])

    OUTPUT_FILE.write_text(
        cleaned_text,
        encoding="utf-8"
    )
    print("Text Preprocessing Completed!")
    print(f"Output saved at: {OUTPUT_FILE}")
    print("\nCleaned Text Preview:\n")
    print(cleaned_text[:1000])
    
    filtered_tokens = remove_stopwords(tokens)
    print("\nTokens Before Stopword Removal:", len(tokens))
    print("Tokens After Stopword Removal:", len(filtered_tokens))
    print("\nFirst 30 Filtered Tokens:")
    print(filtered_tokens[:30])
    
    lemmatized_tokens = lemmatize_tokens(filtered_tokens)
    print("\nTotal Lemmatized Tokens:", len(lemmatized_tokens))
    print("\nFirst 30 Lemmatized Tokens:")
    print(lemmatized_tokens[:30])
    
    final_text = " ".join(lemmatized_tokens)
    OUTPUT_FILE.write_text(
    final_text,
    encoding="utf-8"
    )

print("\nFinal NLP Preprocessing Saved!")

def tokenize_text(text: str):

    tokens = wordpunct_tokenize(text)

    return tokens
def remove_stopwords(tokens):
      stop_words=set(stopwords.words('english'))
      important_words = {
        "not", "no", "nor", "without",
        "must", "shall", "should", "required"
    }
      stop_words=stop_words-important_words
      filtered_tokends=[
          word for word in tokens if word not in stop_words
      ]
      return filtered_tokends

def lemmatize_tokens(tokens):
    text=' '.join(tokens)
    doc=nlp(text)
    lemmatized_tokens=[
        token.lemma_ for token in doc if not token.is_punct
    ]
    return lemmatized_tokens
        

if __name__ == "__main__":
    preprocess_tender()

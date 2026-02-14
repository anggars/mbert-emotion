from transformers import pipeline

def run_prediction(text: str):
    print(f"Loading model from '{'anggars/xlm-emotion'}'...")
    classifier = pipeline("text-classification", model="anggars/xlm-emotion")
    
    results = classifier(text)
    
    print(f"Input Text : '{text}'")
    print(f"Prediction : {results}")
    return results

if __name__ == "__main__":
    sample_text = "This is a sample text to verify that the model is functioning correctly."
    run_prediction(sample_text)

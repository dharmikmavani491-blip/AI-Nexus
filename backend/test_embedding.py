from sentence_transformers import SentenceTransformer

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!")

text = "Create an AI chatbot"

embedding = model.encode(text)

print(f"Embedding dimension: {len(embedding)}")
print("First 10 values:")
print(embedding[:10])
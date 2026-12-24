from wordllama import WordLlama

# A small embedding model (16 MB) that runs on any laptop, no GPU needed.
model = WordLlama.load()


def embed(texts):
    """Turn a list of texts into a 2D array: one vector of 256 numbers per text.
    norm=True makes every vector length 1, so a dot product = cosine similarity."""
    return model.embed(texts, norm=True)


if __name__ == "__main__":
    sentences = [
        "How many vacation days do I get?",
        "Every employee gets 25 days of paid time off.",
        "Laptops are replaced every 3 years.",
    ]
    vectors = embed(sentences)
    print("shape:", vectors.shape)
    print("first numbers:", vectors[0][:6].round(3))
    print("question vs time off:", round(float(vectors[0] @ vectors[1]), 3))
    print("question vs laptops: ", round(float(vectors[0] @ vectors[2]), 3))

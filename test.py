from backend.chunking import chunk_text

text = "This is a sample text that will be chunked into smaller pieces. The chunking function will split this text based on the specified chunk size and overlap. Each chunk will contain a portion of the original text, allowing for easier processing and analysis."
result = chunk_text(text, chunk_size=10, overlap=2)
print(result)
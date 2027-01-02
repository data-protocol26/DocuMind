def chunk_text(text, chunk_size=200, overlap=40):
    words = text.split()
    chunks = []

    condition1 = chunk_size > 0
    condition2 = overlap >= 0
    condition3 = overlap < chunk_size

    if not (condition1 and condition2 and condition3):
        raise ValueError("Invalid chunking parameters")

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks


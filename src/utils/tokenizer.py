class Tokenizer:
    def __init__(self, max_length=512):
        self.max_length = max_length

    def tokenize(self, text):
        tokens = text.split()  # Simple whitespace tokenization
        return tokens[:self.max_length]

    def detokenize(self, tokens):
        return ' '.join(tokens)  # Join tokens back into a string

    def encode(self, text):
        tokens = self.tokenize(text)
        return [hash(token) % (10 ** 8) for token in tokens]  # Simple encoding using hash

    def decode(self, encoded_tokens):
        # This is a placeholder for decoding logic
        return " ".join([str(token) for token in encoded_tokens])  # Placeholder for actual decoding logic
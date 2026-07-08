import re


class SimpleTokenizerV1:
    def __init__(self, vocab):
        self.str_to_int = vocab         #store vocabulary as a class attribute
        self.int_to_str = {i:s for s,i in vocab.items()} #creates an inverse vocabulary that maps token IDs back to the original text tokens

    # prpocess input text into token IDs
    def encode(self, text):
        preprocessed = re.split(r'([,.?_!"()\']|--|\\s)', text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]

        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    # converts token IDs back into text
    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])

        text = re.sub(r'\s+([,.?!"()\\\'])', r'\\1', text)
        return text


tokenizer = SimpleTokenizerV1(vocab)
text = "It's the last he painted, you know, Mrs. Gisburn said with pardonable pride."

ids = tokenizer.encode(text)
print(ids)

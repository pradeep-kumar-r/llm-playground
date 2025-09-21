import torch.nn as nn
import torch


class TokenEmbedding(nn.Module):
    def __init__(self, vocab_size, d_model):
        self.embed = nn.Embedding(vocab_size, d_model)

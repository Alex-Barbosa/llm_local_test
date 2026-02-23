import torch
from transformers import pipeline

# 1. Verify GPU
print(f"Torch version: {torch.__version__}")
print(f"Is CUDA available? {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"Device Name: {torch.cuda.get_device_name(0)}")
    device = 0
else:
    print("GPU NOT DETECTED. Running on CPU.")
    device = -1

model = pipeline(task="summarization", model="facebook/bart-large-cnn", device=device)

text = "My name is Sarah and I live in London. I am a teacher and I love to read books and go hiking on the weekends."
response = model(text, max_length=50, min_length=25, do_sample=False)
print(response)

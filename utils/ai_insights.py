from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "google/flan-t5-small"

print("Loading AI model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

print("AI model loaded successfully!")


def generate_ai_insight(text):

    prompt = f"""
Analyze the following digital evidence for an investigation.

Identify the main people, suspicious activity, important events,
and provide a concise, neutral investigation insight in 2-3 sentences.
Do not make assumptions that are not supported by the evidence.

Evidence:
{text}
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=120
    )

    return tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

from flask import Flask, request, jsonify
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

app = Flask(__name__)

# Load model sekali
model_name = "deepseek-ai/deepseek-llm-7b-chat"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name,dtype=torch.float16,device_map="auto")

def generate_reply(history):
    # format chat history
    prompt = ""
    for role, msg in history:
        prompt += f"{role.upper()}: {msg}\n"
    prompt+= "ASISTEN:"

    inputs = tokenizer(prompt, return_tensors="py").to(model_device)
    outputs = model.generate (**inputs, max_new_tokens=200,temparature=0.7, top_p=0.9)
    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return reply.split("ASISTEN:")[-1].strip()

@app.route("/chat", methods=["POST"])
def chat():
    data  = request.json
    history = data.get("history", [])
    if not history:
        return jsonify({"error": "history required"}), 400
    reply = generate_reply(history)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
conversation_history = []

def update_memory(question, answer):
    conversation_history.append((question, answer))

def get_memory():
    context = ""
    for q, a in conversation_history[-3:]:
        context += f"Q: {q}\nA: {a}\n"
    return context
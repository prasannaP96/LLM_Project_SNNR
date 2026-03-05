# memory/memory.py

memory_store = {
    "chat_history": [],
    "steps": []
}


def add_message(message):
    memory_store["chat_history"].append(message)


def add_step(step):
    memory_store["steps"].append(step)


def get_memory():
    return memory_store
from config import mem0_API_KEY
from mem0 import MemoryClient

mem0_client = MemoryClient(api_key=mem0_API_KEY)

def add_memory(role, content, selected_user):
    messages = [
        {
            "role": role,
            "content": content
        }
    ]
    mem0_client.add(
        messages= messages,
        user_id = selected_user
    )

def search_memory(query, selected_user):
    result = mem0_client.search(
        query=query,
        filters={"user_id": selected_user},
        top_k=5
    )

    memories = []

    for memory in result["results"]:
        memories.append({
            "memory": memory["memory"],
            "created_at": memory.get("created_at"),
            "updated_at": memory.get("updated_at")
        })

    return memories


def format_memories(memories):
    if not memories:
        return "User Long-Term Memories:\n\nNo relevant memories found."

    formatted = "User Long-Term Memories:\n\n"

    for index, memory in enumerate(memories, start=1):
        created = memory.get("created_at", "Unknown")

        # Show only the date if a full ISO timestamp is present
        if created != "Unknown":
            created = created.split("T")[0]

        formatted += (
            f"{index}.\n"
            f"Memory: {memory['memory']}\n"
            f"Learned: {created}\n\n"
        )

    return formatted

def users_list():
    users = mem0_client.users()
    return [user["name"] for user in users["results"]]

def create_user(name):
    mem0_client.add(
        messages=[
            {"role": "user", "content": "This is a new user"}
        ],
        user_id = name
    )
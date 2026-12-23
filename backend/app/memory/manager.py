"""Memory placeholder.

Persistent memory is not implemented in this foundation. Add explicit consent,
review, deletion, retention, and privacy controls before connecting storage.
"""


class MemoryManager:
    async def get_context(self, conversation_id: str) -> list[dict[str, str]]:
        return []

    async def store_turn(self, conversation_id: str, user_message: str, assistant_message: str) -> None:
        return None

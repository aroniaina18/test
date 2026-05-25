import json
from uuid import UUID
from typing import Dict, Set
from fastapi import WebSocket

from application.interfaces.services.i_connection_tracker import IConnectionTracker
from application.interfaces.services.i_real_time_publisher import IRealtimePublisher
from application.dtos.discussion.message_dto import MessageOutput

class WebSocketConnectionManager(IConnectionTracker, IRealtimePublisher):
    def __init__(self):
        self._active_user_discussions: Dict[UUID, Set[UUID]] = {}
        self._active_connections: Dict[UUID, Set[WebSocket]] = {}


    def is_user_in_discussion(self, user_id: UUID, discussion_id: UUID) -> bool:
        user_rooms = self._active_user_discussions.get(user_id, set())
        return discussion_id in user_rooms

    
    async def publish_message(self, discussion_id: UUID, message: MessageOutput) -> None:
        """Envoie le message à toutes les connexions WebSocket actives dans cette discussion."""
        if discussion_id in self._active_connections:
            
            payload = {
                "event": "new_message",
                "data": {
                    "id": str(message.id),
                    "discussion_id": str(message.discussion_id),
                    "sender_id": str(message.sender_id),
                    "content": message.content,
                    "created_at": message.created_at.isoformat()
                }
            }
            
            for connection in self._active_connections[discussion_id]:
                try:
                    await connection.send_text(json.dumps(payload))
                except Exception:
                    pass

    async def publish_notification(self, user_id: UUID, content: str) -> None:
        """Note : Si l'utilisateur n'est pas dans la discussion mais connecté sur l'app globale."""
 
        pass


    async def connect(self, user_id: UUID, discussion_id: UUID, websocket: WebSocket):
        await websocket.accept()
        
  
        if user_id not in self._active_user_discussions:
            self._active_user_discussions[user_id] = set()
        self._active_user_discussions[user_id].add(discussion_id)

  
        if discussion_id not in self._active_connections:
            self._active_connections[discussion_id] = set()
        self._active_connections[discussion_id].add(websocket)

    def disconnect(self, user_id: UUID, discussion_id: UUID, websocket: WebSocket):
  
        if discussion_id in self._active_connections:
            self._active_connections[discussion_id].discard(websocket)
            if not self._active_connections[discussion_id]:
                del self._active_connections[discussion_id]

        if user_id in self._active_user_discussions:
            self._active_user_discussions[user_id].discard(discussion_id)
            if not self._active_user_discussions[user_id]:
                del self._active_user_discussions[user_id]
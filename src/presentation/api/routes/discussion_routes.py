from uuid import UUID
from typing import List
from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect, HTTPException, status


from ....application.dtos.discussion.discussion_dto import DiscussionSummaryOutput
from ....application.dtos.discussion.message_dto import MessageCreateInput, MessageOutput


from ....application.use_cases.discussion.list_discussion_message import GetDiscussionMessagesUseCase
from ....application.use_cases.discussion.list_discussions import ListUserDiscussionsUseCase
from ....application.use_cases.discussion.send_message import SendMessageUseCase


from ....application.services.websocket_manager import WebSocketConnectionManager

router = APIRouter(prefix="/discussions", tags=["Discussions"])

ws_manager = WebSocketConnectionManager()



@router.get("/", response_model=List[DiscussionSummaryOutput])
def get_my_discussions(
    user_id: UUID,  
    use_case: ListUserDiscussionsUseCase = Depends()  # Anticipation DI
):
    """Récupère la liste des conversations de l'utilisateur avec le compteur de non-lus."""
    return use_case.execute(user_id=user_id)


@router.get("/{discussion_id}/messages", response_model=List[MessageOutput])
def get_discussion_messages(
    discussion_id: UUID,
    user_id: UUID,  
    use_case: GetDiscussionMessagesUseCase = Depends()
):
    """Charge l'historique des messages d'une discussion et remet le compteur de non-lus à zero."""
    return use_case.execute(discussion_id=discussion_id, user_id=user_id)


@router.websocket("/ws/{discussion_id}")
async def websocket_chat_endpoint(
    websocket: WebSocket,
    discussion_id: UUID,
    user_id: UUID,  
    send_message_use_case: SendMessageUseCase = Depends()
):
    """
    Route WebSocket gérant la connexion active d'un utilisateur dans une discussion spécifique.
    """
    await ws_manager.connect(user_id=user_id, discussion_id=discussion_id, websocket=websocket)
    
    try:
        while True:
            raw_data = await websocket.receive_text()
            
            import json
            try:
                payload = json.loads(raw_data)
                message_content = payload.get("content", "").strip()
            except json.JSONDecodeError:
                message_content = raw_data.strip()

            if not message_content:
                continue

            input_dto = MessageCreateInput(
                discussion_id=discussion_id,
                sender_id=user_id,
                content=message_content
            )

            send_message_use_case.execute(data=input_dto)
            

    except WebSocketDisconnect:
    
        ws_manager.disconnect(user_id=user_id, discussion_id=discussion_id, websocket=websocket)
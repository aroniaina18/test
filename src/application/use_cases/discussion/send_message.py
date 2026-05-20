import uuid
from datetime import datetime

from ...dtos.discussion.message_dto import MessageCreateInput, MessageOutput
from ....domain.entities.message import Message
from ...interfaces.i_discussion_uow import IDiscussionUnitOfWork
from ...interfaces.services.i_connection_tracker import IConnectionTracker
from ...interfaces.services import IRealtimePublisher

class SendMessageUseCase:
    def __init__(
        self, 
        uow: IDiscussionUnitOfWork, 
        connection_tracker: IConnectionTracker,
        publisher: IRealtimePublisher
    ):
        self.uow = uow
        self.connection_tracker = connection_tracker
        self.publisher = publisher

    def execute(self, data: MessageCreateInput) -> MessageOutput:
            discussion = self.uow.discussion_repository.get_by_id(data.discussion_id)
            if not discussion:
                raise ValueError(f"Discussion {data.discussion_id} introuvable.")

            try:
                receiver_id = next(uid for uid in discussion.user_id if uid != data.sender_id)
            except StopIteration:
                raise ValueError("Aucun destinataire trouvé dans cette discussion.")

            message_entity = Message(
                id=uuid.uuid4(),
                id_discussion=data.discussion_id,
                sender_id=data.sender_id,
                content=data.content
            )
            
            self.uow.message_repository.add(message_entity)

            output_dto = MessageOutput(
                id=message_entity.id,
                discussion_id=message_entity.id_discussion,
                sender_id=message_entity.sender_id,
                content=message_entity.content,
                created_at=datetime.now()
            )

            is_active = self.connection_tracker.is_user_in_discussion(receiver_id, data.discussion_id)
            
            if is_active:
                self.publisher.publish_message(data.discussion_id, output_dto)
            else:
                self.uow.discussion_repository.increment_unread_count(data.discussion_id, receiver_id)
                self.publisher.publish_notification(receiver_id, "Nouveau message reçu")
            
            self.uow.commit()
            return output_dto
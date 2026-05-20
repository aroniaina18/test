from uuid import UUID
from typing import List
from datetime import datetime

from ...interfaces import IDiscussionUnitOfWork
from ...dtos import MessageOutput

class GetDiscussionMessagesUseCase:
    def __init__(self, uow: IDiscussionUnitOfWork):
        self.uow = uow

    def execute(self, discussion_id: UUID, user_id: UUID) -> List[MessageOutput]:
        with self.uow:
            messages = self.uow.message_repository.get_by_discussion(discussion_id)
            
            self.uow.discussion_repository.reset_unread_count(discussion_id, user_id)
            self.uow.commit()

            return [
                MessageOutput(
                    id=m.id,
                    discussion_id=m.id_discussion,
                    sender_id=m.sender_id,
                    content=m.content,
                    created_at=datetime.now() 
                ) for m in messages
            ]
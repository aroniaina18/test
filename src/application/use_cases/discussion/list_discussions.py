from uuid import UUID
from typing import List

from ...interfaces.i_discussion_uow import IDiscussionUnitOfWork
from ...dtos.discussion.discussion_dto import DiscussionSummaryOutput

class ListUserDiscussionsUseCase:
    def __init__(self, uow: IDiscussionUnitOfWork):
        self.uow = uow

    def execute(self, user_id: UUID) -> List[DiscussionSummaryOutput]:
        with self.uow:
            results = self.uow.discussion_repository.get_user_discussions_with_unread(user_id)
            
            output = []
            for item in results:
                output.append(DiscussionSummaryOutput(
                    id=item['discussion'].id,
                    interlocutor_name=getattr(item['interlocutor'], 'email', 'Utilisateur'),
                    last_message=item.get('last_message_content', ""),
                    unread_count=item['unread_count']
                ))
            return output
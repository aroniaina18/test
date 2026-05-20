import uuid
from typing import List

from ....domain.entities.evaluation import Evaluation
from ....domain.value_objects.rating import Rating
from ...dtos.evaluation.evaluation_dto import EvaluationCreateInput, EvaluationUpdateInput, EvaluationOutput
from ...interfaces.i_evaluation_uow import IEvaluationUnitOfWork
from ...mappers.evaluation_mapper import EvaluationMapper
from ...exceptions import (
    EvaluationNotFoundException,
    UnauthorizedEvaluationActionException,
    UserNotFoundException
)

class EvaluationUseCase:
    def __init__(self, uow: IEvaluationUnitOfWork):
        self.uow = uow

    # --- MÉTHODES D'ACTION (Existantes) ---

    def add_evaluation(self, data: EvaluationCreateInput) -> EvaluationOutput:
        with self.uow:
            assessor = self.uow.user_repository.get_by_id(data.assessor_id)
            assessee = self.uow.user_repository.get_by_id(data.assessee_id)
            
            if not assessor or not assessee:
                raise UserNotFoundException("Assesseur ou évalué introuvable.")
            
            evaluation = Evaluation(
                id=uuid.uuid4(),
                assessor=assessor,
                assessee=assessee,
                rating=Rating(data.rating_value),
                review=data.review
            )

            self.uow.evaluation_repository.add(evaluation)
            self._update_user_score(assessee.id)
            
            self.uow.commit()
            return EvaluationMapper.to_output(evaluation, assessee.score)

    def update_evaluation(self, data: EvaluationUpdateInput) -> EvaluationOutput:
        with self.uow:
            evaluation = self.uow.evaluation_repository.get_by_id(data.evaluation_id)
            if not evaluation:
                raise EvaluationNotFoundException(str(data.evaluation_id))

            if evaluation.assessor.id != data.assessor_id:
                raise UnauthorizedEvaluationActionException()

            evaluation.rating = Rating(data.new_rating_value)
            evaluation.review = data.new_review
            
            self.uow.evaluation_repository.update(evaluation)
            self._update_user_score(evaluation.assessee.id)
            
            self.uow.commit()
            return EvaluationMapper.to_output(evaluation, evaluation.assessee.score)

    def delete_evaluation(self, evaluation_id: uuid.UUID, assessor_id: uuid.UUID) -> None:
        with self.uow:
            evaluation = self.uow.evaluation_repository.get_by_id(evaluation_id)
            if not evaluation:
                raise EvaluationNotFoundException(str(evaluation_id))

            if evaluation.assessor.id != assessor_id:
                raise UnauthorizedEvaluationActionException()

            assessee_id = evaluation.assessee.id
            self.uow.evaluation_repository.delete(evaluation_id)
            self._update_user_score(assessee_id)
            self.uow.commit()

    # --- NOUVELLES MÉTHODES DE LECTURE ---

    def get_all_received_evaluations(self, user_id: uuid.UUID) -> List[EvaluationOutput]:
        """Liste l'intégralité des évaluations reçues par l'utilisateur"""
        with self.uow:
            user = self.uow.user_repository.get_by_id(user_id)
            if not user:
                raise UserNotFoundException(str(user_id))
            
            evaluations = self.uow.evaluation_repository.get_all_by_assessee(user_id)
            return [EvaluationMapper.to_output(e, user.score) for e in evaluations]

    def get_top_5_evaluations(self, user_id: uuid.UUID) -> List[EvaluationOutput]:
        """Liste les 5 meilleures notes reçues"""
        with self.uow:
            user = self.uow.user_repository.get_by_id(user_id)
            if not user:
                raise UserNotFoundException(str(user_id))
            
            evaluations = self.uow.evaluation_repository.get_top_evaluations_by_assessee(user_id, limit=5)
            return [EvaluationMapper.to_output(e, user.score) for e in evaluations]

    def get_bottom_5_evaluations(self, user_id: uuid.UUID) -> List[EvaluationOutput]:
        """Liste les 5 pires notes reçues"""
        with self.uow:
            user = self.uow.user_repository.get_by_id(user_id)
            if not user:
                raise UserNotFoundException(str(user_id))
            
            evaluations = self.uow.evaluation_repository.get_bottom_evaluations_by_assessee(user_id, limit=5)
            return [EvaluationMapper.to_output(e, user.score) for e in evaluations]

    # --- LOGIQUE INTERNE ---

    def _update_user_score(self, user_id: uuid.UUID) -> None:
        evaluations = self.uow.evaluation_repository.get_all_by_assessee(user_id)
        user = self.uow.user_repository.get_by_id(user_id)
        
        if not evaluations:
            user.score = None
        else:
            total = sum(e.rating.score for e in evaluations)
            user.score = round(total / len(evaluations), 2)
        
        self.uow.user_repository.update(user)
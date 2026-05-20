class EvaluationApplicationException(Exception):
    pass

class EvaluationNotFoundException(EvaluationApplicationException):
    def __init__(self, evaluation_id: str):
        super().__init__(f"L'évaluation {evaluation_id} n'existe pas.")

class UnauthorizedEvaluationActionException(EvaluationApplicationException):
    def __init__(self):
        super().__init__("Vous n'êtes pas l'auteur de cette évaluation.")
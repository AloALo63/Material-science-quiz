from models import AnswerOption, PhaseResult


class QuizEngine:


    def __init__(self, results: dict[str, PhaseResult]):
        self.results = results

    def evaluate(self, selected_options: list[AnswerOption]) -> tuple[PhaseResult, dict[str, int]]:
        scores = {phase: 0 for phase in self.results}

        for option in selected_options:
            scores[option.phase] += option.points

        winner_phase = max(scores, key=scores.get)
        return self.results[winner_phase], scores

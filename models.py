class QuizElement:
    

    def __init__(self, text: str):
        self.text = text

    def __str__(self) -> str:
        return self.text


class AnswerOption(QuizElement):
    

    def __init__(self, text: str, phase: str, points: int = 1):
        super().__init__(text)
        self.phase = phase
        self.points = points


class Question(QuizElement):
    

    def __init__(self, text: str, options: list[AnswerOption]):
        super().__init__(text)
        self.options = options


class PhaseResult(QuizElement):
    

    def __init__(self, title: str, text: str):
        super().__init__(text)
        self.title = title


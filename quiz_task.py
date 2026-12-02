
from base_task import AcademicTask

class Quiz(AcademicTask):
    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)
        self.__total_questions = total_questions
        self.__correct_answers = 0

    def submit_work(self):
        if self.is_graded or self.is_submitted:
            print("Quiz already submitted or graded!")
        else:
            self.is_submitted = True
            print("Quiz submitted!")

    def grade_work(self, correct_answers):
        if not self.is_submitted:
            print("Submit the quiz first!")
        elif correct_answers < 0 or correct_answers > self.__total_questions:
            print("Invalid number of correct answers!")
        else:
            self.__correct_answers = correct_answers
            self.score = (correct_answers / self.__total_questions) * self.max_points
            self.is_graded = True
            print(f"Score: {self.score}/{self.max_points}")

    def get_details(self):
        print(f"Quiz: {self.title}")
        print(f"Max Points: {self.max_points}")
        print(f"Total Questions: {self.__total_questions}")
        print(f"Correct Answers: {self.__correct_answers}")
        print(f"Score: {self.score}/{self.max_points}")
        print(f"Submitted: {self.is_submitted}")
        print(f"Graded: {self.is_graded}")

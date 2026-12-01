
from base_task import AcademicTask
class Quiz(AcademicTask):
    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)
        self.__total_questions = total_questions
        self.__correct_answers = 0
        
    def submit_work(self):
        if self.is_graded:
            print(f"Quiz '{self.title}' has already been graded. Cannot resubmit.")
        elif self.is_submitted:
            print(f"Quiz '{self.title}' has already been submitted.")
        else:
            print(f"Submitting work for quiz '{self.title}'...")
            self.is_submitted = True
            self.correct_answers = self.__correct_answers
        
    def grade_work(self, correct_answers):
        if not self.is_submitted:
            print(f"Cannot grade quiz '{self.title}' before it is submitted.")
            return
        if not (0 <= correct_answers <= self.__total_questions):
            raise ValueError(f"Correct answers must be between 0 and {self.__total_questions}.")

        self.__correct_answers = correct_answers
        self.score = (correct_answers / self.__total_questions) * self.max_points
        self.is_graded = True
        print(f"Graded quiz '{self.title}': {self.score}/{self.max_points}")
    
    def get_details(self):
        print (f"Quiz Title: {self.title} - Max Points: {self.max_points} - Total Questions: {self.__total_questions} - Correct Answers: {self.__correct_answers} - Score: {self.score}/{self.max_points} - Submitted: {self.is_submitted} - Graded: {self.is_graded}")

from base_task import AcademicTask

class Essay(AcademicTask):
    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count):
        if self.is_submitted or self.is_graded:
            print("Essay already submitted!")
        else:
            self.submitted_word_count = word_count
            self.is_submitted = True
            print("Essay submitted!")

    def grade_work(self):
        if not self.is_submitted:
            print("Submit the essay first!")
        elif self.is_graded:
            print("Essay already graded!")
        else:
            if self.submitted_word_count >= self.__minimum_words:
                self.score = self.max_points
            else:
                self.score = self.max_points - (self.max_points * 0.20)

            self.is_graded = True
            print(f"Score: {self.score}/{self.max_points}")

    def get_details(self):
        print(f"[ESSAY] {self.title} - Max Points: {self.max_points}")
        print(f"Minimum Words: {self.__minimum_words}")
        print(f"Submitted Words: {self.submitted_word_count}")


essay1 = Essay("My Favorite Subject", 50, 300)

essay1.submit_work(350)
essay1.grade_work()
essay1.get_details()

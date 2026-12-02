from abc import ABC, abstractmethod


class AcademicTask(ABC):
    def __init__(self, title, max_points, is_graded=False):
        self.title = title
        self.max_points = max_points
        self.is_submitted = False
        self.is_graded = is_graded
        self.score = 0

    def submit_work(self):
        if self.is_graded:
            print("This task is already graded.")
        elif self.is_submitted:
            print("This task is already submitted.")
        else:
            print("Submitting work...")
            self.is_submitted = True

    @abstractmethod
    def grade_work(self, points):
        pass

    def get_details(self):
        if self.is_graded:
            status = "Graded"
        elif self.is_submitted:
            status = "Submitted"
        else:
            status = "Pending"

        return f"{self.title} - {status}"


class Homework(AcademicTask):
    def grade_work(self, points):
        if not self.is_submitted:
            print("Submit the task first!")
        elif points < 0 or points > self.max_points:
            print("Invalid score!")
        else:
            self.score = points
            self.is_graded = True
            print(f"Score: {self.score}/{self.max_points}")
            
homework1 = Homework("Math Homework", 50)

homework1.submit_work()
homework1.grade_work(40)

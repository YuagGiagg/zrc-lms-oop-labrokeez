
from abc import ABC, abstractmethod

class AcademicTask(ABC):
    def __init__(self, title, max_points, is_graded=False):
        self.title = title
        self.max_points = max_points
        self.is_submitted = False
        self.is_graded = is_graded
        self.score = 0

    def submit_work(self):
        self.is_submitted = True
        print("Task submitted!")

    @abstractmethod
    def grade_work(self, points):
        pass

    def get_details(self):
        print(f"Task: {self.title}")
        print(f"Score: {self.score}/{self.max_points}")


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

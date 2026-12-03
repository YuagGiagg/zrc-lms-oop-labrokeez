#person a
from abc import ABC, abstractmethod


class AcademicTask(ABC):
    def __init__(self, title, max_points, is_graded=False):
        self.title = title
        self.max_points = max_points
        self.is_submitted = False
        self.is_graded = is_graded
        self.score = 0

    def submit_work(self):
        pass

    @abstractmethod
    def grade_work(self, points):
        pass

    def get_details(self):
        pass



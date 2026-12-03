
class StudentProfile:
    def __init__(self, student_name, student_id, total_score = 0):
        self.student_name = student_name
        self.student_id = student_id
        self.__total_score = 0

    def add_points(self, points_earned):
        self.__total_score += points_earned

    def get_current_score(self):
        return self.__total_score

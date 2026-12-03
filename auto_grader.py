#hi
class BatchGrader:
    def process_grades(self, assignment_list, student_profile):
         print(f"---Running Autog-Grader for {student_profile.student_name}---")   

         for assignment in assignment_list :
            details = assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)

         print(f"Final Grade Processed! Total Score: {student_profile.get_current_score()}")

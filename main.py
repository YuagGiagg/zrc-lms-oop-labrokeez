from base_task import AcademicTask
from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader

if __name__ == "__main__":
    print("PORTAL TESTING")
    portal = CoursePortal("Verity")
    portal.lock_portal()
    portal.accept_submission("Lord Verity")

    print("\nSTUDENT TESTING")
    student1 = StudentProfile("Lord Verity", "VRTY677")
    student1.add_points(50)
    print(f"Current Score: {student1.get_current_score()}")
    print(f"Student Name: {student1.student_name}, Student ID: {student1.student_id}")

    # --- Practical 2 / Finals Week Integration ---
    print("\nQUIZ TESTING")
    quiz1 = Quiz("Science Quiz", 50, 20)
    quiz1.submit_work()
    quiz1.grade_work(-15)

    print("\nESSAY TESTING")
    essay1 = Essay("My Favorite Subject", 50, 300)
    essay1.submit_work(350)
    essay1.grade_work()
    essay1.get_details()

    print("\nBATCH GRADER TESTING")
    student = StudentProfile("Scar", "M4M4123")
    open_portal = CoursePortal("CS Finals")
    open_portal.accept_submission(student.student_name)

    quiz_a = Quiz("Math Quiz", 100, 20)
    quiz_a.submit_work(19)

    quiz_b = Quiz("Physics Quiz", 50, 15)
    quiz_b.submit_work(10)

    essay_pass = Essay("OOP Concepts", 50, 250)
    essay_pass.submit_work(300)

    essay_short = Essay("Reflection", 50, 250)
    essay_short.submit_work(120)

    assignments = [quiz_a, quiz_b, essay_pass, essay_short]

    grader = BatchGrader()
    grader.process_grades(assignments, student)
def calculate_grade(marks):
    if marks >= 90:
        return "A*"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "N/P"

def check_pass(marks):
    if marks >= 50:
        return "Passed"
    else:
        return "Failed"
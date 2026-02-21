#This code will calculate students average score and determine the letter grade and academic standing.

#Takes 3 scores and calculates the average

def calculateAverage(score1, score2, score3):
    average = (score1 + score2 + score3) / 3
    return round(average, 2)

#Analyze average and determine letter grade

def getLetterGrade(average):
    if 90 <= average <= 100:
        return "A"
    elif 80 <= average < 90:
        return "B"
    elif 70 <= average < 80:
        return "C"
    elif 60 <= average < 70:
        return "D"
    else:
        return "F"

#Analyzes reported letter grade and determine academic standing

def getAcademicStanding(letter):
    if letter == "A":
        return "Excellent"
    elif letter == "B":
        return "Good"
    elif letter == "C":
        return "Satisfactory"
    elif letter == "D":
        return "Needs Improvement"
    else:
        return "Failing"


def main():
    print("=== Student Grade Calculator ===")

#Will Get user input
    score1 = float(input("Enter first test score: "))
    score2 = float(input("Enter second test score: "))
    score3 = float(input("Enter third test score: "))

#Will Validate scores
    if not (0 <= score1 <= 100 and 0 <= score2 <= 100 and 0 <= score3 <= 100):
        print("Error: All scores must be between 0 and 100.")
        return

#Will Calculate results
    average = calculateAverage(score1, score2, score3)
    letter = getLetterGrade(average)
    standing = getAcademicStanding(letter)

#Will Display results
    print("\n=== Results ===")
    print(f"Average Score: {average}")
    print(f"Letter Grade: {letter}")
    print(f"Academic Standing: {standing}")


if __name__ == "__main__":
    main()

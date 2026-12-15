class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def ask_question(self, question, correct_answer):
        print(question)
        user_answer = input("Your answer: ").strip().lower()
        if user_answer == correct_answer:
            print("Correct!")
            self.score += 1
        else:
            print("Incorrect. The correct answer is:", correct_answer)
        self.give_feedback(correct_answer)

    def give_feedback(self, correct_answer):
        
        feedback_dict = {
            "paris": "Paris is the capital of France.",
            "shakespeare": "William Shakespeare wrote 'Romeo and Juliet'.",
            "h2o": "H2O is the chemical symbol for water.",
            "blue whale": "The blue whale is the largest mammal.",
            "seven": "There are seven continents on Earth."
        }
        feedback = feedback_dict.get(correct_answer.lower(), "No feedback available.")
        user_feedback = input("Please provide your feedback for this question: ")
        print("Feedback:", user_feedback)

    def run_quiz(self):
        print("Welcome to the Quiz Game!\n")
        for question, answer in self.questions.items():
            self.ask_question(question, answer)
        print("\nQuiz complete!")
        print("Your final score is:", self.score, "out of", len(self.questions))


def main():
    # Define your questions and answers here
    questions = {
        "What is the capital of France?": "paris",
        "Who wrote 'Romeo and Juliet'?": "shakespeare",
        "What is the chemical symbol for water?": "h2o",
        "What is the largest mammal?": "blue whale",
        "How many continents are there?": "seven"
    }
    quiz = Quiz(questions)

    # Run the quiz
    quiz.run_quiz()


if __name__ == "__main__":
    main()

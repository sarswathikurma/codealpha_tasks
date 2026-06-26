from tkinter import *
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# FAQ Dataset
faq_data = {
    "what is python":
        "Python is a high-level programming language.",

    "what is machine learning":
        "Machine Learning is a branch of AI that enables systems to learn from data.",

    "what is artificial intelligence":
        "Artificial Intelligence is the simulation of human intelligence by machines.",

    "what is tkinter":
        "Tkinter is Python's standard GUI library.",

    "who developed python":
        "Python was developed by Guido van Rossum.",

    "what is deep learning":
        "Deep Learning is a subset of Machine Learning based on neural networks.",

    "what is data science":
        "Data Science is the field of extracting insights from data.",

    "what is nlp":
        "NLP stands for Natural Language Processing."
}

questions = list(faq_data.keys())

# Build TF-IDF Model
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):
    user_vector = vectorizer.transform([user_question.lower()])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    if best_score > 0.3:
        return faq_data[questions[best_match_index]]
    else:
        return "Sorry, I don't know the answer to that question."


def send_message():
    user_input = entry_box.get().strip()

    if user_input == "":
        return

    chat_area.insert(END, "You: " + user_input + "\n")

    answer = get_answer(user_input)

    chat_area.insert(END, "Bot: " + answer + "\n\n")

    entry_box.delete(0, END)

    chat_area.see(END)


# GUI Window
root = Tk()
root.title("Chat UI")
root.geometry("700x500")
root.resizable(False, False)

title_label = Label(
    root,
    text=" Chat UI",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    root,
    width=80,
    height=20,
    font=("Arial", 11)
)
chat_area.pack(padx=10, pady=10)

entry_box = Entry(
    root,
    width=60,
    font=("Arial", 12)
)
entry_box.pack(side=LEFT, padx=10, pady=10)

send_button = Button(
    root,
    text="Send",
    font=("Arial", 12, "bold"),
    command=send_message
)
send_button.pack(side=LEFT, padx=5)

root.mainloop()
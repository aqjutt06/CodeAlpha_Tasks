import tkinter as tk
from tkinter import scrolledtext
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK resource packages quietly
nltk.download('punkt', quiet=True)

# 1. Collect FAQs (Predefined Question & Answer Database)
FAQ_DATA = {
    "What is Code Alpha?": "Code Alpha is an virtual internship platform providing hands-on experience in various tech domains.",
    "How can I get my internship certificate?": "You can secure your certificate by completing at least 2 assigned tasks and submitting them via the designated submission form before the deadline.",
    "What is the duration of the internship?": "Typically, Code Alpha internships last for 4 weeks.",
    "Can I submit tasks late?": "Late submissions depend on management guidelines, but it's highly recommended to submit before the deadline to ensure smooth certificate processing.",
    "Who can I contact for technical support?": "You can reach out to the official Code Alpha support email or message the support channel provided in your offer letter.",
    "Hello hi hey greetings": "Hello! I am your FAQ assistant. How can I help you with your internship queries today?"
}

faq_questions = list(FAQ_DATA.keys())

# 2. NLP Preprocessing function
def preprocess_text(text):
    tokens = nltk.word_tokenize(text.lower())
    return " ".join(tokens)

# Preprocess all target questions in database
preprocessed_faq_questions = [preprocess_text(q) for q in faq_questions]

# 3. Handle Similarity Matching & Logic
def get_bot_response(user_query):
    cleaned_query = preprocess_text(user_query)
    
    # Combine query with database questions for vectorization
    corpus = preprocessed_faq_questions + [cleaned_query]
    
    # Generate TF-IDF Matrix vectors
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Calculate Cosine Similarity between user query (last item) and FAQ questions
    vectors = tfidf_matrix.toarray()
    query_vector = vectors[-1].reshape(1, -1)
    faq_vectors = vectors[:-1]
    
    similarities = cosine_similarity(query_vector, faq_vectors)[0]
    best_match_idx = similarities.argmax()
    highest_score = similarities[best_match_idx]
    
    # Confidence threshold: if match score is below 20%, provide fallback text
    if highest_score > 0.20:
        matched_question = faq_questions[best_match_idx]
        return FAQ_DATA[matched_question]
    else:
        return "I'm sorry, I couldn't find an exact match for your question in my FAQ database. Please try rephrasing it!"

# 4. Create Graphical User Interface
class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("FAQ Support Chatbot")
        self.root.geometry("450x500")
        self.root.configure(bg="#2c3e50")

        # Chat display window area
        self.chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', width=50, height=22, font=("Helvetica", 10), bg="#ecf0f1", fg="#2c3e50")
        self.chat_display.pack(pady=15, padx=10)
        
        # User input field frame
        input_frame = tk.Frame(root, bg="#2c3e50")
        input_frame.pack(fill=tk.X, padx=10, pady=5)

        self.user_input = tk.Entry(input_frame, font=("Helvetica", 11), width=32, bd=2, relief="flat")
        self.user_input.pack(side=tk.LEFT, padx=5, ipady=4)
        self.user_input.bind("<Return>", lambda event: self.send_message())

        send_btn = tk.Button(input_frame, text="Send", command=self.send_message, bg="#e74c3c", fg="white", font=("Helvetica", 10, "bold"), bd=0, padx=15, cursor="hand2")
        send_btn.pack(side=tk.RIGHT, padx=5, ipady=2)

        self.display_system_message("Bot: Welcome! Ask me anything about the Code Alpha internship program.")

    def display_system_message(self, message):
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, message + "\n\n")
        self.chat_display.configure(state='disabled')
        self.chat_display.yview(tk.END)

    def send_message(self):
        query = self.user_input.get().strip()
        if not query:
            return

        self.user_input.delete(0, tk.END)
        
        # Output user message
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, f"You: {query}\n")
        self.chat_display.configure(state='disabled')
        
        # Generate and output bot response
        response = get_bot_response(query)
        self.display_system_message(f"Bot: {response}")

if __name__ == "__main__":
    window = tk.Tk()
    app = ChatbotGUI(window)
    window.mainloop()

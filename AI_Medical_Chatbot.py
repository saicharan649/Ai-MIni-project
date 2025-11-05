import tkinter as tk
from tkinter import scrolledtext

# --- Function to process chatbot responses ---
def chatbot_response(user_input):
    user_input = user_input.lower()

    # Medical knowledge base (expanded responses)
    responses = {
        "fever": "You may have an infection causing the fever. Drink plenty of water, rest well, and monitor temperature. If above 102°F or lasts more than 3 days, consult a doctor.",
        "cold": "Common cold can be due to viral infection. Drink warm fluids, rest, and use steam inhalation. If symptoms persist beyond a week, seek medical advice.",
        "cough": "A cough may result from throat irritation or infection. Drink warm fluids and avoid cold food. If you have chest pain or blood in cough, visit a doctor immediately.",
        "headache": "Headache could be due to stress, dehydration, or migraine. Drink water, relax, and avoid bright lights. If it’s severe or frequent, seek a neurologist.",
        "stomach pain": "Stomach pain can be caused by indigestion, acidity, or infection. Eat light food and avoid spicy meals. If pain is severe or constant, consult a gastroenterologist.",
        "diabetes": "Diabetes management includes healthy diet, regular exercise, and prescribed medication. Monitor blood sugar regularly and avoid sugary foods.",
        "blood pressure": "Maintain a balanced diet, reduce salt intake, and exercise regularly. Take medications as prescribed by your doctor and check BP frequently.",
        "covid": "COVID-19 symptoms include fever, cough, and loss of taste or smell. Isolate, stay hydrated, and get tested immediately. Contact healthcare provider if breathing issues occur.",
        "chest pain": "Chest pain can be serious. If it feels tight or radiates to arm/jaw, it may indicate a heart problem. Seek emergency medical care immediately.",
        "vomiting": "Vomiting can result from food poisoning or infection. Drink ORS to stay hydrated and rest. If vomiting persists or includes blood, see a doctor.",
        "diarrhea": "Diarrhea causes dehydration. Drink ORS, eat bland food, and avoid street food. Consult a doctor if it lasts more than 2 days.",
        "asthma": "Asthma causes breathing difficulty due to airway inflammation. Use prescribed inhalers and avoid dust, smoke, or cold weather.",
        "depression": "Depression is treatable. Talk to someone you trust, practice relaxation, and seek help from a psychologist or psychiatrist.",
        "anxiety": "Try deep breathing, meditation, and regular exercise. Avoid caffeine. If anxiety affects daily life, seek professional therapy.",
        "skin rash": "Rashes may be due to allergies or infections. Apply calamine lotion and keep skin clean. Visit a dermatologist if rash spreads.",
        "eye pain": "Eye pain could result from strain or infection. Rinse eyes with clean water and avoid screens. Consult an ophthalmologist if redness persists.",
        "toothache": "Toothache may be due to cavity or gum infection. Rinse with warm salt water and avoid sweets. Visit a dentist soon.",
        "back pain": "Maintain proper posture, stretch regularly, and avoid lifting heavy objects. Apply heat to the affected area. Consult orthopedist if pain continues.",
        "burn": "Cool the burn under running water for 10 minutes, do not apply ice. Cover lightly with a clean cloth and see a doctor for severe burns.",
        "injury": "Clean the wound with antiseptic and cover it. If bleeding is heavy or wound is deep, visit a hospital for dressing.",
        "allergy": "Allergies can cause sneezing, rashes, or itching. Avoid known allergens and take antihistamines if prescribed.",
        "thank": "You're most welcome! Always here to assist you with your health concerns.",
        "hi": "Hello! I’m your AI Medical Assistant. Tell me your symptoms and I’ll guide you.",
        "hello": "Hello! How can I assist you with your health today?",
        "bye": "Goodbye! Take care and stay healthy.",
    }

    # Find best matching response
    for keyword, reply in responses.items():
        if keyword in user_input:
            return reply

    # Default safe response
    return "I couldn't find a specific answer for that. Please provide more details about your symptoms or consult a doctor for accurate diagnosis."

# --- Function to send message ---
def send_message():
    user_input = user_entry.get()
    chat_window.insert(tk.END, "You: " + user_input + "\n", "user")
    response = chatbot_response(user_input)
    chat_window.insert(tk.END, "Bot: " + response + "\n\n", "bot")
    user_entry.delete(0, tk.END)

# --- GUI Setup ---
root = tk.Tk()
root.title("AI-Based Medical Chatbot")
root.geometry("520x600")
root.resizable(False, False)
root.config(bg="#e8f0fe")

# --- Chat Display Area ---
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=25, font=("Arial", 10))
chat_window.pack(padx=10, pady=10)
chat_window.tag_config("user", foreground="blue")
chat_window.tag_config("bot", foreground="green")

# --- User Input Field ---
user_entry = tk.Entry(root, width=45, font=("Arial", 12))
user_entry.pack(side=tk.LEFT, padx=10, pady=10)

# --- Send Button ---
send_button = tk.Button(root, text="Send", command=send_message, bg="#0078D7", fg="white", font=("Arial", 10, "bold"))
send_button.pack(side=tk.LEFT)

# --- Welcome Message ---
chat_window.insert(tk.END, "Bot: Hello! I’m your AI Healthcare Assistant.\nTell me your symptoms to get medical help.\n\n", "bot")

root.mainloop()

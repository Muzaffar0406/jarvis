import google.generativeai as genai

API_KEY = "AIzaSyDVE60UzVmOUOCZZ8gjvFRwyavpijMyKFk"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

chat = model.start_chat()

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Chat ended.")
        break
    response = chat.send_message(user_input)
    print("Jarvis:", response.text)
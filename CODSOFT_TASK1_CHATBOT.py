import random
import requests
from datetime import datetime
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# ==========================
# Configuration
# ==========================

# Get your FREE API key from:
# https://openweathermap.org/api
API_KEY = "YOUR_OPENWEATHER_API_KEY"

history = []

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
    "Why did Python go to school? To improve its class. 😄",
    "Debugging is like being the detective in a crime movie where you are also the criminal. 🤣",
    "Why do Java developers wear glasses? Because they don't C#. 😆",
    "There are only 10 types of people: those who understand binary and those who don't. 😎"
]

# ==========================
# Weather Function
# ==========================

def get_weather(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            return "❌ City not found."

        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]

        return (
            f"🌤 Weather in {city.title()}\n"
            f"🌡 Temperature : {temp}°C\n"
            f"☁ Condition   : {weather}\n"
            f"💧 Humidity   : {humidity}%"
        )

    except:
        return "❌ Unable to fetch weather."

# ==========================
# Welcome Screen
# ==========================

print(Fore.CYAN + "=" * 60)
print(Fore.GREEN + "🤖        Welcome to CodSoft AI Chatbot")
print(Fore.YELLOW + "Type 'help' to see available commands.")
print(Fore.RED + "Type 'bye' to exit.")
print(Fore.CYAN + "=" * 60)

# ==========================
# Main Loop
# ==========================

while True:

    user = input(Fore.BLUE + "\nYou : ").lower().strip()

    if user == "":
        continue

    history.append(("You", user))

    # ---------------- Greeting ----------------

    if user in ["hello", "hi", "hey"]:

        reply = "😊 Hello! Nice to meet you."

    elif "how are you" in user:

        reply = "😄 I'm doing great. Thanks for asking!"

    elif "your name" in user:

        reply = "🤖 I'm a Rule-Based AI Chatbot developed for CodSoft Internship."

    elif "creator" in user:

        reply = "👨‍💻 I was created using Python."

    # ---------------- Date ----------------

    elif "date" in user:

        reply = datetime.now().strftime("📅 Today's Date : %d-%m-%Y")

    # ---------------- Time ----------------

    elif "time" in user:

        reply = datetime.now().strftime("🕒 Current Time : %I:%M:%S %p")

    # ---------------- Calculator ----------------

    elif user.startswith("calculate"):

        expression = user.replace("calculate", "").strip()

        try:
            answer = eval(expression)

            reply = f"🧮 Answer = {answer}"

        except:

            reply = "❌ Invalid mathematical expression."

    # ---------------- Joke ----------------

    elif "joke" in user:

        reply = random.choice(jokes)

    # ---------------- Weather ----------------

    elif user.startswith("weather"):

        city = user.replace("weather", "").strip()

        if city == "":
            reply = "Usage: weather city_name"
        elif API_KEY == "YOUR_OPENWEATHER_API_KEY":
            reply = "⚠ Please add your OpenWeatherMap API key first."
        else:
            reply = get_weather(city)

    # ---------------- AI ----------------

    elif "ai" in user:

        reply = "🤖 AI stands for Artificial Intelligence."

    # ---------------- Python ----------------

    elif "python" in user:

        reply = "🐍 Python is one of the most popular programming languages for AI."

    # ---------------- Motivation ----------------

    elif "motivate" in user:

        quotes = [
            "💪 Never stop learning.",
            "🚀 Success comes from consistency.",
            "🌟 Small progress every day leads to big results.",
            "🔥 Believe in yourself."
        ]

        reply = random.choice(quotes)

    # ---------------- History ----------------

    elif "history" in user:

        print(Fore.YELLOW + "\n========== Conversation History ==========\n")

        for person, text in history:
            print(Fore.CYAN + f"{person}: {text}")

        print(Fore.YELLOW + "\n==========================================")

        continue

    # ---------------- Help ----------------

    elif "help" in user:

        reply = """
📌 Available Commands

👋 hello / hi / hey
😊 how are you
🤖 your name
👨 creator

📅 date
🕒 time

🧮 calculate 45*8
😂 joke

🌤 weather hyderabad

🐍 python
🤖 ai

💪 motivate

📜 history

👋 bye
"""

    # ---------------- Bye ----------------

    elif user == "bye":

        reply = "👋 Goodbye! Have a wonderful day."

        history.append(("Bot", reply))

        print(Fore.GREEN + "\nBot :", reply)

        break

    # ---------------- Unknown ----------------

    else:

        reply = "🤔 Sorry, I don't understand that command. Type 'help'."

    history.append(("Bot", reply))

    print(Fore.GREEN + "\nBot :", reply)

# ==========================
# Save Chat History
# ==========================

with open("chat_history.txt", "w", encoding="utf-8") as file:

    for person, message in history:

        file.write(f"{person}: {message}\n")

print(Fore.MAGENTA + "\n💾 Conversation saved to chat_history.txt")
print(Fore.CYAN + "❤️ Thank you for using the chatbot!")
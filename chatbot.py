import time
import random

# ─────────────────────────────────────────────
#  Rule-Based Response Dictionary
#  Each key = a trigger phrase (or part of it)
#  Each value = list of possible replies
# ─────────────────────────────────────────────
RESPONSES = {

    # ── Greetings ──────────────────────────────
    "hello":        ["Hey there! 👋 Great to see you!", 
                     "Hello! How's your day going? 😊",
                     "Hi hi! I was waiting for someone to talk to! 🎉"],

    "hi":           ["Hey! 👋 What's up?",
                     "Hii! How can I help you today? 😄",
                     "Hello there! Nice to meet you! 🤝"],

    "hey":          ["Hey! 😊 What's going on?",
                     "Heyyy! How are you doing?",
                     "Hey! Talk to me — I'm all ears! 👂"],

    "good morning": ["Good morning! ☀️ Hope your day is amazing!",
                     "Morning! Rise and shine! 🌅",
                     "Good morning! Did you have a good sleep? 😴"],

    "good night":   ["Good night! 🌙 Sweet dreams!",
                     "Night night! Get some rest! 😴",
                     "Good night! See you tomorrow! ⭐"],

    # ── How are you ────────────────────────────
    "how are you":  ["I'm doing great, thanks for asking! 😊 What about you?",
                     "Feeling fantastic! I'm a chatbot so I'm always happy 😄",
                     "Pretty good! Ready to chat! 💬"],

    "how are u":    ["I'm doing awesome! How about you? 😊",
                     "Great as always! What's up with you?"],

    "what's up":    ["Not much, just here to chat with you! 😄",
                     "All good on my end! What about you?",
                     "Just chilling! What's on your mind? 💭"],

    "i'm fine":     ["That's great to hear! 😊",
                     "Glad you're doing fine! Anything I can help with?",
                     "Awesome! Keep smiling! 😄"],

    "i am fine":    ["That's wonderful! 🎉",
                     "Happy to hear that! What's on your mind?"],

    "not good":     ["Oh no, I'm sorry to hear that 😔 Want to talk about it?",
                     "That's okay, we all have bad days. I'm here for you! 💙",
                     "Aww, hope things get better soon! 🤗"],

    "i'm sad":      ["I'm really sorry you're feeling sad 😢 I'm here to listen.",
                     "It's okay to feel sad sometimes. Want to talk about it? 💙",
                     "Sending you virtual hugs! 🤗 Things will get better!"],

    # ── Name / identity ────────────────────────
    "what is your name": ["My name is Byte! 🤖 Your friendly chatbot!",
                          "I'm Byte — built with Python, powered by curiosity! 🐍"],

    "who are you":       ["I'm Byte, your personal chatbot! 🤖 Ask me anything!",
                          "Just a friendly bot here to chat with you! 😊"],

    "your name":         ["My name is Byte! 🤖 Nice to meet you!",
                          "They call me Byte! What's your name? 😊"],

    # ── Age ────────────────────────────────────
    "how old are you":   ["I was just born when this code was run! 😄 So... pretty young!",
                          "Age is just a number — but I'm fresher than your browser cache! 😂"],

    # ── What can you do ────────────────────────
    "what can you do":   ["I can chat with you, answer basic questions, and keep you company! 💬",
                          "I can talk, joke around, and make your day a little brighter! ✨"],

    "help":              ["Sure! You can talk to me about:\n"
                          "   • Greetings  (hello, hi, hey)\n"
                          "   • How you're feeling  (happy, sad, tired)\n"
                          "   • General questions  (name, age, jokes)\n"
                          "   • Or just have a normal conversation! 😊",],

    # ── Jokes ──────────────────────────────────
    "joke":         ["Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
                     "Why did the Python programmer wear glasses? Because he couldn't C! 😂",
                     "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads 😂"],

    "funny":        ["Okay okay — Why don't scientists trust atoms? Because they make up everything! 😂",
                     "Here's one: Why did the scarecrow win an award? Because he was outstanding in his field! 🌾😂"],

    # ── Compliments ────────────────────────────
    "you're awesome": ["Aww, thank you! You're pretty awesome yourself! 😊🌟",
                       "That made my day! You're the best! 🎉"],

    "you're smart":   ["That's so sweet of you! 🤖 I try my best!",
                       "Thank you! I learned from the best — Python! 🐍😄"],

    "thank you":    ["You're welcome! 😊 Anytime!",
                     "Happy to help! 🌟",
                     "No problem at all! That's what I'm here for! 💬"],

    "thanks":       ["Anytime! 😊",
                     "You're welcome! Feel free to chat more! 🎉"],

    # ── Feelings / mood ────────────────────────
    "i'm happy":    ["Yay! That makes me happy too! 🎉😄",
                     "Love that energy! Keep smiling! 😊✨"],

    "i am happy":   ["That's amazing! Spread that happiness! 🌟",
                     "Wonderful! Happiness looks good on you! 😄"],

    "i'm tired":    ["Get some rest! You deserve it! 😴💤",
                     "Aww, take a break! Self-care is important! 🛌"],

    "i'm bored":    ["Let's fix that! Want to hear a joke? 😄 Just type 'joke'!",
                     "Bored? Talk to me! I've got endless conversation! 💬"],

    "i'm excited":  ["Yesss! That energy is contagious! 🎉🔥 What are you excited about?",
                     "Excitement level: 1000%! Tell me more! 🚀"],

    # ── Goodbye ────────────────────────────────
    "bye":          ["Goodbye! It was great chatting with you! 👋😊",
                     "See you later! Take care! 🌟",
                     "Bye bye! Come back soon! 😄"],

    "goodbye":      ["Goodbye! Have a wonderful day! 👋",
                     "Take care! It was a pleasure talking to you! 😊"],

    "see you":      ["See you later! 👋 Don't be a stranger!",
                     "Catch you on the flip side! 😄✌️"],

    "quit":         ["Aww, leaving already? Goodbye! 👋 Hope to chat again soon!"],
    "exit":         ["Alright, bye! Take care! 👋😊"],
}

# ─────────────────────────────────────────────
#  Fallback replies when nothing matches
# ─────────────────────────────────────────────
FALLBACKS = [
    "Hmm, I'm not sure I understood that 🤔 Could you rephrase?",
    "Interesting! Tell me more 😊",
    "I'm still learning! Try asking me something else 💬",
    "That's a bit beyond me right now 😅 Try typing 'help' to see what I can do!",
    "Oops! I didn't catch that 😬 Could you say it differently?",
]

# ─────────────────────────────────────────────
#  Match user input to a response
# ─────────────────────────────────────────────
def get_response(user_input):
    text = user_input.lower().strip()

    # Check if any key phrase is found inside the user input
    for key, replies in RESPONSES.items():
        if key in text:
            return random.choice(replies)

    # Nothing matched → use a fallback
    return random.choice(FALLBACKS)


# ─────────────────────────────────────────────
#  Typing effect — makes it feel more alive
# ─────────────────────────────────────────────
def type_out(text, delay=0.025):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()  # newline at end


# ─────────────────────────────────────────────
#  Welcome screen
# ─────────────────────────────────────────────
def welcome():
    print("""
                                                  
      B Y T E  —  Your Friendly Chatbot      
                                                  
   Talk to me! I understand greetings,            
   feelings, jokes, questions & more.             
                                                  
   Type  'help'  to see what I can do.            
   Type  'bye'   to end the chat.                 

    """)
    time.sleep(0.4)
    type_out("  Byte: Hey there! I'm Byte 🤖 What's on your mind today? 😊\n")


# ─────────────────────────────────────────────
#  Main chat loop
# ─────────────────────────────────────────────
def main():
    welcome()

    EXIT_WORDS = {"bye", "goodbye", "exit", "quit", "see you"}

    while True:
        try:
            user_input = input("  You:  ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Byte: Oops! Looks like you closed the chat. Goodbye! 👋\n")
            break

        # ── Empty input ────────────────────────
        if not user_input:
            print("  Byte: You didn't say anything! 😄 Go ahead, type something!\n")
            continue

        # ── Get and display response ───────────
        response = get_response(user_input)
        print()
        type_out(f"  Byte: {response}")
        print()

        # ── Check for exit words ───────────────
        if any(word in user_input.lower() for word in EXIT_WORDS):
            break


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
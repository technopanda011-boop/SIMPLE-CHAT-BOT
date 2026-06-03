def simple_chatbot():
    print("🤖 Chatbot: Hello! I'm a simple robot. Let's chat! (Type 'bye' to exit)")
    print("-" * 50)
    
    while True:
        user_input = input("You: ").lower().strip()
        
        if user_input == "hello" or user_input == "hi":
            print("🤖 Chatbot: Hi there! Great to meet you.")
            
        elif user_input == "how are you":
            print("🤖 Chatbot: I'm doing great, thanks for asking! how about you?")
            
        elif user_input == "what is your name?":
            print("🤖 Chatbot: I'm just a basic Python chatbot.")
            
        elif user_input == "bye" or user_input == "goodbye":
            print("🤖 Chatbot: Goodbye! Have a wonderful day!")
            break
            
        else:
            print("🤖 Chatbot: Sorry, I'm still learning! I didn't quite catch that.")
            
        print()

simple_chatbot()
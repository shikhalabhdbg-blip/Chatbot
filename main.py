import time

def askie_chatbot():
    # 1. Greet the user
    print("Hello! I am Askie, your friendly AI assistant. 🤖")
    time.sleep(1) # Adds a small, realistic pause
    
    # 2. Ask for their name
    name = input("What is your name? ")
    print(f"\nIt's wonderful to meet you, {name}! Let's chat.")
    time.sleep(1)

    # 3. Main conversation loop
    while True:
        print("\n--- Askie's Menu ---")
        print("1. Ask for a joke")
        print("2. Ask for a fun fact")
        print("3. Ask for a motivational quote")
        print("4. Exit conversation")
        
        # Offer assistance
        choice = input("\nHow can I help you today? (Enter 1, 2, 3, or 4): ")

        # 4. Handle the user's choice
        if choice == "1":
            print("\nAskie: Why don't scientists trust atoms?")
            time.sleep(1.5)
            print("Askie: Because they make up everything! ⚛️😂")
            
        elif choice == "2":
            print("\nAskie: Did you know? Honey never spoils. You could theoretically eat 3,000-year-old Egyptian tomb honey! 🍯")
            
        elif choice == "3":
            print("\nAskie: 'The expert in anything was once a beginner.' Keep coding! 💻✨")
            
        elif choice == "4":
            print(f"\nAskie: Goodbye, {name}! Have a fantastic day! 👋")
            break # Breaks the loop and ends the program
            
        else:
            print("\nAskie: Hmm, I didn't quite understand that choice. Please type 1, 2, 3, or 4.")
        
        time.sleep(2) # Gives the user time to read the response

# Run the chatbot
askie_chatbot()
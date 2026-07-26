# Simple Customer Interaction Chatbot

print("===================================")
print(" Welcome to Customer Support Bot ")
print("===================================\n")

print("Type 'exit' to end the chat.\n")

while True:

    # Take user input
    user = input("You : ")

    # Convert input to lowercase
    user = user.lower()

    # Greeting
    if user == "hello" or user == "hi":
        print("Bot : Hello! How can I help you today?")

    # Asking about products
    elif "product" in user:
        print("Bot : We provide laptops, mobile phones, and accessories.")

    # Asking about price
    elif "price" in user:
        print("Bot : Prices vary depending on the product model.")

    # Asking about delivery
    elif "delivery" in user:
        print("Bot : Delivery usually takes 3 to 5 business days.")

    # Asking about payment
    elif "payment" in user:
        print("Bot : We accept UPI, Credit Card, Debit Card, and Cash on Delivery.")

    # Asking about return policy
    elif "return" in user:
        print("Bot : Products can be returned within 7 days.")

    # Asking about contact
    elif "contact" in user:
        print("Bot : You can contact us at support@gmail.com")

    # Thank you message
    elif "thank you" in user or "thanks" in user:
        print("Bot : You're welcome! Have a great day.")

    # Exit condition
    elif user == "exit":
        print("Bot : Thank you for visiting. Goodbye!")
        break

    # Default response
    else:
        print("Bot : Sorry, I did not understand your question.")
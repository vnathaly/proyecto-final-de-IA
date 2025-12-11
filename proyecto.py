import string
import nltk

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("The 'punkt' resource was not found, downloading...")
    nltk.download('punkt')


INTENTIONS_DATA = {
    "greeting": {
        "keywords": ["hello", "hi", "good morning", "good afternoon", "hey", "what's up"],
        "response": "Hello! I am the Student Support virtual assistant. How can I help you with your academic or technical process today?"
    },
    "farewell": {
        "keywords": ["bye", "goodbye", "see you later", "later", "thanks", "thank you"],
        "response": "It was a pleasure assisting you! Have a great day. If you need more help with registration or IT support, I'm here."
    },
    "academic_registration": {
        "keywords": ["schedule", "registration", "courses", "enrollment", "grades", "semester", "re-enrollment", "reenrollment"],
        "response": "The course registration period is from **January 15th to 25th**. Please check your student portal for your specific time slot."
    },
    "it_support": {
        "keywords": ["virtual campus", "platform", "password", "key", "internet", "wifi", "access", "email", "login"],
        "response": "If you are having problems with your **password or Virtual Campus access**, please call 555-IT-HELP (Ext. 200), or visit the IT Support office in Building A."
    }
}

FALLBACK_RESPONSE = "I apologize, I did not understand your academic or technical query. Could you please rephrase your question?"


def preprocess_text(user_input):
    """
    1. Converts to lowercase.
    2. Removes punctuation.
    3. Tokenizes (splits into words using the simple string split method).
    """
    text_lower = user_input.lower()
    text_no_punctuation = text_lower.translate(str.maketrans('', '', string.punctuation))
    
    tokens = text_no_punctuation.split() 
    
    return tokens


def classify_intent(tokens):
    """
    Classifies the intent by checking for keyword matches in the tokens.
    """
    for intent, data in INTENTIONS_DATA.items():
        for keyword in data["keywords"]:
            if keyword in tokens:
                return intent
    return "fallback"


def get_response(intent):
    """
    Returns the programmed response for the detected intent.
    """
    if intent == "fallback":
        return FALLBACK_RESPONSE
    else:
        return INTENTIONS_DATA[intent]["response"]


def run_interactive_chatbot():
    print("🎓🤖 **Starting University Support Assistant**")
    print("Type 'bye' or 'exit' to end the conversation.")
    print("----------------------------------------------------")

    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ['bye', 'exit', 'quit']:
            print(f"Chatbot: {get_response('farewell')}") 
            break
            
        tokens = preprocess_text(user_input)
        
        detected_intent = classify_intent(tokens)
        
        chatbot_response = get_response(detected_intent)

        print(f"Chatbot: {chatbot_response}")
        print(f"   (Processed Tokens: {tokens})")
        print(f"   (Detected Intent: {detected_intent})\n") 

if __name__ == "__main__":
    run_interactive_chatbot()
    
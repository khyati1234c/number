from textblob import TextBlob
import nltk


# Download required NLTK data (only needed once)
nltk.data.find('tokenizers/punkt')


def analyze_sentiment(text):
   """Analyze sentiment of text using TextBlob"""
   polarity = TextBlob(text).sentiment.polarity
  
   if polarity > 0.25:
       sentiment_type = "Positive"
       emoji = "😊"
   elif polarity < -0.25:
       sentiment_type = "Negative"
       emoji = "😞"
   else:
       sentiment_type = "Neutral"
       emoji = "😐"
  
   return polarity, sentiment_type, emoji


def display_history(conversation_history):
   """Display conversation history"""
   if not conversation_history:
       print("No conversation history yet.")
       return
  
   print("\n📜 Conversation History:")
   for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, start=1):
       emoji = "😊" if sentiment_type == "Positive" else "😞" if sentiment_type == "Negative" else "😐"
       print(f"{idx}. {emoji} {text} (Polarity: {polarity:.2f}, {sentiment_type})")


def main():
   """Main program function"""
   print("🐍 Welcome to Sentiment Spy! 🐍")
  
   # Get user name
   user_name = input("Please enter your name: ").strip()
   if not user_name:
       user_name = "Mystery Agent"
  
   # Initialize conversation history
   conversation_history = []
  
   # Display instructions
   print(f"\nHello, {user_name}!")
   print("Type a sentence and I'll analyze its sentiment with TextBlob.")
   print("Type 'reset', 'history', or 'exit' to quit.\n")
  
   # Main loop
   while True:
       user_input = input(">> ").strip()
      
       if not user_input:
           print("Please enter some text or a valid command.")
           continue
      
       # Handle commands
       if user_input.lower() == "exit":
           print(f"\n👋 Exiting Sentiment Spy. Farewell, {user_name}!")
           break
      
       elif user_input.lower() == "reset":
           conversation_history.clear()
           print("🗑️ All conversation history cleared!")
           continue
      
       elif user_input.lower() == "history":
           display_history(conversation_history)
           continue
      
       # Analyze sentiment
       polarity, sentiment_type, emoji = analyze_sentiment(user_input)
      
       # Store in history
       conversation_history.append((user_input, polarity, sentiment_type))
      
       # Display result
       print(f"{emoji} {sentiment_type} sentiment detected! (Polarity: {polarity:.2f})")
      
       # Optional: Show polarity value for reference
       if polarity > 0.5:
           print("   Very positive!")
       elif polarity > 0:
           print("   Slightly positive")
       elif polarity < -0.5:
           print("   Very negative!")
       elif polarity < 0:
           print("   Slightly negative")
       else:
           print("   Neutral")


if __name__ == "__main__":
   main()

from textblob import TextBlob
import nltk


# Download required NLTK data (only needed once)
nltk.data.find('tokenizers/punkt')


def analyze_sentiment(text):
   """Analyze sentiment of text using TextBlob"""
   polarity = TextBlob(text).sentiment.polarity
  
   if polarity > 0.25:
       sentiment_type = "Positive"
       emoji = "😊"
   elif polarity < -0.25:
       sentiment_type = "Negative"
       emoji = "😞"
   else:
       sentiment_type = "Neutral"
       emoji = "😐"
  
   return polarity, sentiment_type, emoji


def display_history(conversation_history):
   """Display conversation history"""
   if not conversation_history:
       print("No conversation history yet.")
       return
  
   print("\n📜 Conversation History:")
   for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, start=1):
       emoji = "😊" if sentiment_type == "Positive" else "😞" if sentiment_type == "Negative" else "😐"
       print(f"{idx}. {emoji} {text} (Polarity: {polarity:.2f}, {sentiment_type})")


def main():
   """Main program function"""
   print("🐍 Welcome to Sentiment Spy! 🐍")
  
   # Get user name
   user_name = input("Please enter your name: ").strip()
   if not user_name:
       user_name = "Mystery Agent"
  
   # Initialize conversation history
   conversation_history = []
  
   # Display instructions
   print(f"\nHello, {user_name}!")
   print("Type a sentence and I'll analyze its sentiment with TextBlob.")
   print("Type 'reset', 'history', or 'exit' to quit.\n")
  
   # Main loop
   while True:
       user_input = input(">> ").strip()
      
       if not user_input:
           print("Please enter some text or a valid command.")
           continue
      
       # Handle commands
       if user_input.lower() == "exit":
           print(f"\n👋 Exiting Sentiment Spy. Farewell, {user_name}!")
           break
      
       elif user_input.lower() == "reset":
           conversation_history.clear()
           print("🗑️ All conversation history cleared!")
           continue
      
       elif user_input.lower() == "history":
           display_history(conversation_history)
           continue
      
       # Analyze sentiment
       polarity, sentiment_type, emoji = analyze_sentiment(user_input)
      
       # Store in history
       conversation_history.append((user_input, polarity, sentiment_type))
      
       # Display result
       print(f"{emoji} {sentiment_type} sentiment detected! (Polarity: {polarity:.2f})")
      
       # Optional: Show polarity value for reference
       if polarity > 0.5:
           print("   Very positive!")
       elif polarity > 0:
           print("   Slightly positive")
       elif polarity < -0.5:
           print("   Very negative!")
       elif polarity < 0:
           print("   Slightly negative")
       else:
           print("   Neutral")


if __name__ == "__main__":
   main()


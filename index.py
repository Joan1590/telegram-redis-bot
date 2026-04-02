import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import redis
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Telegram bot
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

# Initialize Redis client pool for robust connections
# Using decode_responses=True ensures we get strings back instead of bytes
redis_client = redis.Redis(
    host='localhost', 
    port=6379, 
    db=0, 
    decode_responses=True
)

# Listen for the /start command to initialize the interaction
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Extract the chat_id, which is the actual ID needed to send notifications
    chat_id = message.chat.id
    
    # Create an elegant keyboard layout requesting contact information
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    
    # The request_contact=True parameter is mandatory to trigger Telegram's native prompt
    contact_button = KeyboardButton(text="📱 Share my number", request_contact=True)
    markup.add(contact_button)
    
    # Send a formatted message with the interactive keyboard
    welcome_text = (
        "<b>Welcome!</b>\n\n"
        "To receive notifications, click the button below "
        "to securely share your phone number."
    )
    
    bot.send_message(
        chat_id, 
        welcome_text, 
        reply_markup=markup, 
        parse_mode='HTML'
    )

# Handler specifically for when the user shares their contact
@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    # Extract necessary variables from the incoming message
    chat_id = message.chat.id
    phone_number = message.contact.phone_number
    
    # Clean the phone number to ensure a consistent format (removes '+' or spaces)
    clean_phone = ''.join(filter(str.isdigit, phone_number))
    
    # Define a consistent key structure for Redis
    redis_key = f"telegram:user:{clean_phone}"
    
    # Store the chat_id in Redis permanently. 
    # By omitting the 'ex' (expires) parameter, the key has no TTL (lives FOREVER).
    redis_client.set(name=redis_key, value=chat_id)
    
    # Create an elegant keyboard layout requesting contact information so the button stays
    markup = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    contact_button = KeyboardButton(text="📱 Share my number", request_contact=True)
    markup.add(contact_button)

    # Confirm successful storage to the user
    success_text = (
        "✅ <b>Account Linked!</b>\n\n"
        "Your notifications are active and your registration is saved permanently."
    )
    
    bot.send_message(
        chat_id, 
        success_text, 
        reply_markup=markup,
        parse_mode='HTML'
    )

if __name__ == '__main__':
    # Start the bot
    bot.infinity_polling()
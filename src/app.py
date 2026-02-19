import telebot
import base
import convert_currency as cc
import requests

bot = telebot.TeleBot(base.TOKEN)

base_currency= ''
target_currency = ''

print('bot created')


def get_movie_info_by_name(m_name):
    url = f"https://moviesapi.ir/api/v1/movies"
    parameter = {'q': m_name}
    response = requests.get(url, params=parameter)

    if response.status_code != 200:
        return 'Error'
    else:
        response = response.json()


        if len(response['data']) == 0:
            return None
            
        
        data = response['data'][0]
        title = data['title']
        year = data['year']
        country = data['country']
        imdb_rating = data['imdb_rating']
        genres = '، '.join(data['genres']) if isinstance(data['genres'], list) else data['genres']
        return(title, year, country, imdb_rating, genres)

#-------------------------------------
@bot.message_handler(commands=['movie'])
def movie_command(message):
    parts = message.text.split(' ', 1)

    if len(parts) < 2:
        bot.reply_to(message, 'لطفا اسم فیلم را وارد کنید , /movie inception مثال')
        return

    movie_name = parts[1]
    bot.send_message(message.chat.id, f'🔍در حال جست و جوی فیلم')
    
    result = get_movie_info_by_name(movie_name)

    if result == 'Error':
        bot.send_message(message.chat.id,'خطا در ارتباط با سرور ')
    elif result is None:
        bot.send_message(message.chat.id,'فیلم مورد نظر پیدا نشد ')
    else:
        title, year, country, imdb_rating, genres = result
        movie_info = f'''
🎬 *{title}*

📆سال: {year}
🌍کشور: {country}
⭐IMDb: {imdb_rating}/10
🎭ژانر: {genres}
'''
        bot.send_message(message.chat.id,movie_info, parse_mode='Markdown')


@bot.message_handler(commands=['start'])
def send_message(message):
    bot.reply_to(message, 'به ربات آموزشی گروه خانه برنامه نویسان خوش آمدید')


@bot.message_handler(commands=['help', 'need'])
def send_message(message):
    bot.send_message(message.chat.id, 'برای پشتیبانی به شماره 123 تماس بگیرید')


@bot.message_handler(commands=['news'])
def send_message(message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    first_btn = telebot.types.InlineKeyboardButton(text='varzesh3', url='https://varzesh3.com')
    scnd_btn = telebot.types.InlineKeyboardButton(text='general news', url='https://entekhab.ir')
    markup.add(first_btn, scnd_btn)
    bot.send_message(message.chat.id, 'یگ گزینه را انتخاب کنید', reply_markup=markup)


@bot.message_handler(commands=['menu'])
def send_message(message):
    markup = telebot.types.ReplyKeyboardMarkup()
    first_btn = telebot.types.KeyboardButton('تماس با ما')
    second_btn = telebot.types.KeyboardButton('درباره ما')
    third_btn = telebot.types.KeyboardButton('⬅')
    markup.add(first_btn, second_btn, third_btn)
    bot.send_message(message.chat.id, 'یگ گزینه را انتخاب کنید', reply_markup=markup)



@bot.message_handler(commands=['convert'])
def send_message(message):
    msg = bot.send_message(message.chat.id, 'لطفا ارز مبدا را وارد کنید')
    bot.register_next_step_handler(msg, get_base_currency)

def get_base_currency(message):
    global base_currency

    base_currency = message.text.upper()
    msg = bot.send_message(message.chat.id, 'لطفا ارز مقصد را وارد کنید')
    bot.register_next_step_handler(msg, get_target_currency)

def get_target_currency(message):
    global target_currency

    target_currency = message.text.upper()
    rate = cc.exchange_rate(base_currency, target_currency)
    bot.send_message(message.chat.id, f'نرخ تبدیل ارز برابر است با , {rate}')



@bot.message_handler(func= lambda message: True)
def send_message(message):

    if message.text == 'تماس با ما' :
        email = 'aph@gmail.com'
        mobile_phone = '09022188548'
        info = f'email: {email}, mobile_phone: {mobile_phone}'
        bot.send_message(message.chat.id, info)

    elif message.text == 'درباره ما' :
        bot.send_message(message.chat.id, 'گروه خانه برنامه نویسان خیلی خطرناک هستند')

    elif message.text == '⬅' :
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, 'بازگشت به صفحه اصلی', reply_markup=markup)

    else:
        bot.send_message(message.chat.id, 'پیام شما را متوجه نشدم لطفا مجددا بررسی بفرمایید')





if __name__ == '__main__':
    bot.infinity_polling()
import asyncio
from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButton,
    FSInputFile,
    InputMediaPhoto
)
from aiogram.fsm.context import FSMContext
from forms.states import Form
from datetime import datetime

router = Router()

@router.message(Command('start'))
@router.message(F.text == 'Перезапуск')
async def start(msg: Message):
    await msg.answer('*Здарова*', parse_mode='Markdown', reply_markup=ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text='Перезапуск')], [KeyboardButton(text='Позырить расписание')]], resize_keyboard=True
    ))
    await msg.answer('*Выбери действие*', parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text='Скинуть фото', callback_data='send_photo')],
                [InlineKeyboardButton(text='Посмотреть расписание', callback_data='get_schedule')],
                [InlineKeyboardButton(text='Все расписание(поштучно)', callback_data='all_schedule_once'), InlineKeyboardButton(text='Все расписание(целиком)', callback_data='all_schedule_wholly')],
            ]
        ))


weekdays = {1: 'monday', 2: 'tuesday', 3: 'wednesday', 4: 'thursday', 5: 'friday', 6: 'pluv', 7: 'pluv'}
weekdays_caption = {1: 'Понедельник💀', 2: 'Вторник😰', 3: 'Среда😦', 4: 'Четверг🙂', 5: 'Пятница🤩', 6: '(Сб)Сегодня чилируем😎', 7: '(Вс)Вроде да вроде нет😁'}
weekdays_album = [InputMediaPhoto(media=FSInputFile(f'media/{weekdays.get(i)}.png'), caption='Расписание 10\'А\'' if i == 1 else None) for i in range(1,6)]
# ^^^ генератор списка где все фотографии собираются в один альбом для отправки пользователю ^^^

def get_schedule_day():
    day = datetime.now().isoweekday()
    file_name = weekdays.get(day)
    caption = weekdays_caption.get(day)

    return FSInputFile(f'media/{file_name}.png'), caption

@router.message(F.text == 'Позырить расписание')
async def get_schedule(msg: Message):
    photo, caption = get_schedule_day()
    await msg.answer_photo(photo, caption) 

@router.callback_query(lambda c: c.data == 'get_schedule')
async def get_schedule_callback(callback: CallbackQuery):
    photo, caption = get_schedule_day()
    await callback.message.answer_photo(photo, caption)
    await callback.answer()

@router.callback_query(lambda c: c.data == 'all_schedule_wholly')
async def get_all_schedule_wholly(cb: CallbackQuery):
    await cb.message.answer_media_group(weekdays_album)
    await cb.answer()

@router.callback_query(lambda c: c.data == 'all_schedule_once')
async def get_all_schedule(callback: CallbackQuery):
    for i in range(1,8):
        file_names = weekdays.get(i)
        captions = weekdays_caption.get(i)
        photo = FSInputFile(f'media/{file_names}.png')
        await callback.message.answer_photo(photo, captions)
    await callback.answer()

@router.callback_query(lambda c: c.data == 'send_photo')
async def send_photo(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer('Жду 1 фото и подпиши его(по желанию)')
    await state.set_state(Form.waiting_photo)
    await callback.answer()

@router.message(F.photo)
async def process_photo(msg: Message, bot: Bot, state: FSMContext):
    photo = msg.photo[-1]
    file_id = photo.file_id
    
    if msg.caption:
        photo_name = msg.caption
    else:
        photo_name = photo.file_unique_id
    
    file_name = photo_name + '.png'
    

    file = await bot.get_file(file_id)
    file_path = file.file_path
    
    local_path = f'media/{file_name}'

    await bot.download_file(file_path, destination=local_path)

    await msg.answer(f'Получил фото с id: <code>{file_id}</code>', parse_mode='html')
    # await msg.answer_photo(file_id, caption='На позырь что скинул ты же')
    await state.clear()

@router.message()
async def handler(msg: Message):
    await msg.answer('Открываю меню...')
    await start(msg) # неужели я додумался вызывать функцию а не делать еще две
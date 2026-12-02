from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from app.data import tasks
reply_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Список устройств")
        ],
        [
            KeyboardButton(text="Создать устройство")
        ]
    ], 
    resize_keyboard=True,
    input_field_placeholder="Тыкай кнопки"
)

inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Список устройств",
                callback_data="task_list")
        ]
    ]
)

status_choice = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Работает", callback_data="active"),
         InlineKeyboardButton(text="В простое", callback_data="idle")],
    ]
)


async def inline_tasks():
    keyboard = InlineKeyboardBuilder()
    for task in tasks.get_tasks():
        keyboard.add(InlineKeyboardButton(text=task["name"], callback_data=task["name"]))

    return keyboard.adjust(2).as_markup()
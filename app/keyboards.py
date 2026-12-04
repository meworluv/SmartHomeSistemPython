from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from app.tasklist import tasks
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

priority_choice = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Высокий", callback_data="1")],
        [InlineKeyboardButton(text="Средний", callback_data="2")],
        [InlineKeyboardButton(text="Низкий", callback_data="3")]
    ]   
)


async def inline_tasks():
    keyboard = InlineKeyboardBuilder()
    for task in tasks.get_tasks_names():
        print(task[0])
        keyboard.add(InlineKeyboardButton(text=task[0], callback_data=task[0]))

    return keyboard.adjust(2).as_markup()
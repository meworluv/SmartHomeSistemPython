from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from app.tasklist import tasks
main_menu = ReplyKeyboardMarkup(     # Основная клавиатура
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

status_choice = InlineKeyboardMarkup(   # Клавиатура выбора статуса устройства. Отображается при создании устройства
    inline_keyboard=[
        [InlineKeyboardButton(text="Работает", callback_data="active"),
         InlineKeyboardButton(text="В простое", callback_data="idle")],
    ]
)

priority_choice = InlineKeyboardMarkup(     # Клавиатура выбора приоритета устройства. Отображается при создании устройства
    inline_keyboard=[
        [InlineKeyboardButton(text="Высокий", callback_data="1")],
        [InlineKeyboardButton(text="Средний", callback_data="2")],
        [InlineKeyboardButton(text="Низкий", callback_data="3")]
    ]   
)



async def inline_tasks(user_id: str):
    """Инлайн клавиатура с списком задач. Создается через билдер"""
    # TODO: Переделать функционал, список должен отображаться не в кнопках, а в сообщении
    keyboard = InlineKeyboardBuilder()
    for task in tasks.get_tasks_names(user_id):
        keyboard.add(InlineKeyboardButton(text=task[0], callback_data=task[0]))

    return keyboard.adjust(2).as_markup()
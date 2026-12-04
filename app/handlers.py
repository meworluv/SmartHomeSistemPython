from aiogram import F, Router
from aiogram.filters import Command, CommandStart, CommandObject
from aiogram.types import Message, CallbackQuery
import app.keyboards as kb
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.tasklist import tasks

router = Router()

class Task(StatesGroup):
    name = State()
    is_active = State()
    priority = State()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.reply(f"Добро пожаловать в SmartHome, {message.from_user.first_name}!\nВыберите действие:", reply_markup=kb.reply_keyboard)

@router.message(Command("help"))
async def help_handler(message: Message):
    await message.answer("Доступные команды: /start, /help, /device, /say")

@router.message(Command("device"))
async def device_handler(message: Message, command: CommandObject):
    device_name = command.args
    await message.answer(f"Выбрано устройство: {device_name}")

@router.message(Command("say"))
async def say_handler(message: Message, command: CommandObject):
    if not command.args:
        await message.answer("Вы ничего не написали!")
    else:
        await message.answer(f"Ты написал: {command.args}")

@router.message(Command("get_photo"))
async def send_photo(message: Message):
    await message.answer_photo(photo="https://isvet.ru/wp-content/uploads/2017/08/lampochka-edisona-08065.jpg", 
                               caption="Лампочка")

@router.message(F.text == "Список устройств")
async def device_list_handler(message: Message):
    await message.answer("Список устройств", reply_markup=await kb.inline_tasks())

@router.message(F.text == "Создать устройство")
async def create_task(message: Message, state: FSMContext):
    await state.set_state(Task.name)
    await message.answer("Введите название устройства")

@router.message(Task.name)
async def set_task_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Task.is_active)
    await message.answer("Выберите статус устройства", reply_markup=kb.status_choice)

@router.callback_query(Task.is_active)
async def set_task_status(callback: CallbackQuery, state: FSMContext):
    await state.update_data(is_active=callback.data)
    # data = await state.get_data()
    # print(data)
    # tasks.add_task(data)
    # await callback.message.answer(f"Устройство добавлено \nНазвание устройства:{data["name"]} \nСтатус устройства: {data["status"]}")
    await callback.answer()
    await state.set_state(Task.priority)
    await callback.message.answer("Выберите приоритет устройства:", reply_markup=kb.priority_choice)
    # await state.clear()

@router.callback_query(Task.priority)
async def set_task_name(callback: CallbackQuery, state: FSMContext):
    await state.update_data(priority=int(callback.data))
    data = await state.get_data()
    tasks.add_task(data)
    await callback.answer()
    await callback.message.answer(f"""Устройство добавлено
Название устройства:{data["name"]}
Статус устройства: {"Активно" if data["is_active"] else "В простое"}
Приоритет устройства: {"Высокий" if data["priority"] == 1 else "Средний"if data["priority"] == 2 else "Низкий"}""")
    await state.clear()

@router.message(F.photo)
async def photo_handler(message: Message):
    await message.answer(f"ID: {message.photo[-1].file_id}")

@router.message(F.text)
async def unnamed_command_handler(message: Message):
    await message.answer("Пока такой команды нет")

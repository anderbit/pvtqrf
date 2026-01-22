"""Обработчики общих команд"""
import logging
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from config.config import Config
from utils.tony_phrases import get_tony_response
from utils.vertex_ai import VertexAIService

logger = logging.getLogger(__name__)

# Создаём роутер для общих команд
router = Router()

# Глобальный экземпляр сервиса Vertex AI (инициализируется в main.py)
vertex_ai_service: VertexAIService | None = None


def set_vertex_ai_service(service: VertexAIService | None):
    """Устанавливает сервис Vertex AI для использования в обработчиках"""
    global vertex_ai_service
    vertex_ai_service = service
    if service:
        logger.info("Vertex AI сервис установлен для обработчиков")
    else:
        logger.info("Vertex AI сервис отключен, используется режим с предустановленными фразами")


@router.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    ai_status = "с использованием AI" if vertex_ai_service else "с предустановленными фразами"
    await message.answer(
        f"Привет! Я бот, который отвечает в стиле Тони Сопрано.\n"
        f"Просто напиши мне что-нибудь, и я отвечу тебе в моём стиле.\n\n"
        f"Режим работы: {ai_status}\n\n"
        f"Слушай, давай начнём общение, понимаешь?"
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    ai_status = "с использованием AI (Vertex AI)" if vertex_ai_service else "с предустановленными фразами"
    await message.answer(
        f"Слушай, я бот, который отвечает в стиле Тони Сопрано.\n\n"
        f"Режим работы: {ai_status}\n\n"
        f"Команды:\n"
        f"/start - начать общение\n"
        f"/help - показать эту справку"
    )


@router.message(F.text)
async def handle_text_message(message: Message):
    """Обработчик текстовых сообщений"""
    user_message = message.text
    
    try:
        # Если Vertex AI доступен, используем его
        if vertex_ai_service and Config.VERTEX_AI_ENABLED:
            logger.info(f"Генерирую ответ через Vertex AI для: {user_message[:50]}...")
            tony_response = vertex_ai_service.generate_tony_response(user_message)
        else:
            # Иначе используем предустановленные фразы
            logger.info(f"Использую предустановленные фразы для: {user_message[:50]}...")
            tony_response = get_tony_response(user_message)
        
        await message.answer(tony_response)
        
    except Exception as e:
        logger.error(f"Ошибка при обработке сообщения: {e}", exc_info=True)
        # В случае ошибки используем резервный вариант
        fallback_response = get_tony_response(user_message)
        await message.answer(
            f"Слушай, у меня были небольшие проблемы, но вот что я думаю:\n\n{fallback_response}"
        )

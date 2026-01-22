"""Конфигурация приложения"""
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()


class Config:
    """Класс для хранения конфигурации"""
    
    # Токен бота
    BOT_TOKEN: str = os.getenv('TELEGRAM_BOT_TOKEN', '')
    
    # Настройки логирования
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    
    # Настройки Vertex AI
    VERTEX_AI_ENABLED: bool = os.getenv('VERTEX_AI_ENABLED', 'false').lower() == 'true'
    GOOGLE_CLOUD_PROJECT: str = os.getenv('GOOGLE_CLOUD_PROJECT', '')
    GOOGLE_CLOUD_LOCATION: str = os.getenv('GOOGLE_CLOUD_LOCATION', 'us-central1')
    GOOGLE_APPLICATION_CREDENTIALS: str = os.getenv('GOOGLE_APPLICATION_CREDENTIALS', '')
    VERTEX_AI_MODEL: str = os.getenv('VERTEX_AI_MODEL', 'gemini-1.5-flash')
    
    @classmethod
    def validate(cls) -> bool:
        """Проверяет, что все необходимые настройки установлены"""
        if not cls.BOT_TOKEN:
            raise ValueError(
                "TELEGRAM_BOT_TOKEN не установлен в файле .env!\n"
                "Скопируйте .env.example в .env и укажите ваш токен"
            )
        
        # Проверяем настройки Vertex AI, если он включен
        if cls.VERTEX_AI_ENABLED:
            if not cls.GOOGLE_CLOUD_PROJECT:
                raise ValueError(
                    "VERTEX_AI_ENABLED=true, но GOOGLE_CLOUD_PROJECT не установлен!\n"
                    "Укажите ID вашего проекта Google Cloud в .env"
                )
            if not cls.GOOGLE_APPLICATION_CREDENTIALS:
                raise ValueError(
                    "VERTEX_AI_ENABLED=true, но GOOGLE_APPLICATION_CREDENTIALS не установлен!\n"
                    "Укажите путь к JSON файлу с credentials в .env"
                )
        
        return True

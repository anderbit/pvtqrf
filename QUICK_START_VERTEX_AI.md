# ⚡ Быстрый старт: Vertex AI за 5 минут

Краткая шпаргалка для тех, кто уже знаком с Google Cloud.

## 🎯 Минимальные шаги

### 1. Google Cloud Console (2 минуты)

1. [Создайте проект](https://console.cloud.google.com/projectcreate)
   - Запишите **Project ID**

2. [Включите Vertex AI API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com)
   - Нажмите **ENABLE**

3. [Создайте Service Account](https://console.cloud.google.com/iam-admin/serviceaccounts)
   - Имя: `tony-soprano-bot-ai`
   - Роль: **Vertex AI User**
   - Создайте JSON ключ и скачайте

### 2. Настройка проекта (1 минута)

Откройте `.env` и добавьте:

```env
VERTEX_AI_ENABLED=true
GOOGLE_CLOUD_PROJECT=ваш-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=D:\pvtqrf\credentials.json
VERTEX_AI_MODEL=gemini-1.5-flash
```

### 3. Установка (1 минута)

```powershell
.\venv\Scripts\Activate.ps1
pip install google-cloud-aiplatform
```

### 4. Запуск (1 минута)

```powershell
python main.py
```

## ✅ Проверка

В логах должно быть:
```
Vertex AI успешно инициализирован!
Режим работы: с Vertex AI
```

## 🆘 Проблемы?

См. подробную инструкцию: [VERTEX_AI_SETUP.md](VERTEX_AI_SETUP.md)

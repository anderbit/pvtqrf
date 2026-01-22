"""Тестовый скрипт для проверки импорта"""
try:
    from handlers import router, set_vertex_ai_service
    print("OK: Import successful!")
    print(f"   router: {router}")
    print(f"   set_vertex_ai_service: {set_vertex_ai_service}")
    print("\nOK: All functions available!")
except ImportError as e:
    print(f"ERROR: Import error: {e}")
    print("\nChecking module structure...")
    try:
        import handlers
        print(f"   Module handlers loaded: {handlers}")
        print(f"   Module attributes: {dir(handlers)}")
        if hasattr(handlers, 'common'):
            print(f"   handlers.common: {handlers.common}")
            print(f"   common attributes: {dir(handlers.common)}")
    except Exception as e2:
        print(f"   Additional error: {e2}")

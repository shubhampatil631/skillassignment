from motor.motor_asyncio import AsyncIOMotorClient

async def connect_to_mongo(app):
    uri = app.state.settings.MONGODB_URI if hasattr(app.state, 'settings') else None
    # Try to load settings via import to avoid circular imports
    from app.config.settings import settings
    app.state._mongo_client = AsyncIOMotorClient(settings.MONGODB_URI, maxPoolSize=100, minPoolSize=10, socketTimeoutMS=30000)
    app.state.db = app.state._mongo_client.get_default_database()
    app.state.settings = settings

async def close_mongo_connection(app):
    client = getattr(app.state, '_mongo_client', None)
    if client:
        client.close()

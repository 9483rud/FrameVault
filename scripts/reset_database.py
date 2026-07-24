from backend.services.database_service import DatabaseService
if __name__ == '__main__':
    DatabaseService().initialize(seed=True)
    print('FrameVault database reset and seeded.')

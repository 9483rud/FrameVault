from pathlib import Path
import shutil, time
from backend.config import DATABASE_PATH
if __name__ == '__main__':
    dest = Path(f'{DATABASE_PATH}.{int(time.time())}.bak')
    shutil.copy2(DATABASE_PATH, dest)
    print(dest)

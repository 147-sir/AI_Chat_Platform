import sys
from pathlib import Path
from shared.log_config import setup_logger

# 添加项目根目录到路径
BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

# 创建后端日志器
logger = setup_logger(
    name='backend',
    log_file='backend/logs/backend.log'
)

def get_logger(name=None):
    if name:
        return logger.getChild(name)
    return logger

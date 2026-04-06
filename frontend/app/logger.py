import sys
from pathlib import Path

# 添加项目根目录到路径
BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from shared.log_config import setup_logger

# 创建前端日志器
logger = setup_logger(
    name='frontend',
    log_file='frontend/logs/frontend.log'
)

def get_logger(name=None):
    if name:
        return logger.getChild(name)
    return logger
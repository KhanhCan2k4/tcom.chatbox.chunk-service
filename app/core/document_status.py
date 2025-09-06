from enum import Enum

class DocumentStatus(Enum):
    PENDING = 0
    PROCESSING = 1
    SUCCESS = 2
    FAIL = 3

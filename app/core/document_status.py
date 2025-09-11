from enum import Enum

class DocumentStatus(Enum):
    PENDING = 1
    PROCESSING = 2
    DONE = 3
    FAIL = 4

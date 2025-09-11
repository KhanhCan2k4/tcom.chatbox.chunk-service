from enum import Enum

class EmbeddingFactoryConstraint(str, Enum):
    GEMINI = "gemini"
    OPENAI = "openai"

class HeadersConstraint(str,Enum):
    FILE_SECURITY_KEY = "x-file-security-key"
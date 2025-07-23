from passlib.context import CryptContext
from cryptography.fernet import Fernet
import os

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DEFAULT_FERNET_KEY = "untmgBClEfPe0H-PjzXKlHGDd5656Ik2J1Tk5ZPQ9zo="
FERNET_KEY = os.environ.get("FERNET_KEY", DEFAULT_FERNET_KEY)

if isinstance(FERNET_KEY, str):
    FERNET_KEY = FERNET_KEY.encode()

fernet = Fernet(FERNET_KEY)

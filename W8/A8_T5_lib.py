import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hashPassword(PPassword: str) -> str:
    return hashlib.md5(PPassword.encode()).hexdigest()


def readCredentials() -> list:
    Credentials = []
    try:
        with open(CREDENTIALS_FILE, "r", encoding="UTF-8") as File:
            for Line in File:
                Line = Line.strip()
                if Line == "":
                    continue
                Credentials.append(Line.split(DELIMITER))  # [id, username, hash]
    except FileNotFoundError:
        pass
    return Credentials


def saveCredentials(PCredentials: list) -> None:
    with open(CREDENTIALS_FILE, "w", encoding="UTF-8") as File:
        for User in PCredentials:
            File.write(DELIMITER.join(User) + "\n")
    return None


def register(PUsername: str, PPassword: str) -> None:
    NewId = len(readCredentials())
    with open(CREDENTIALS_FILE, "a", encoding="UTF-8") as File:
        File.write(f"{NewId}{DELIMITER}{PUsername}{DELIMITER}{hashPassword(PPassword)}\n")
    return None


def login(PUsername: str, PPassword: str) -> bool:
    Hashed = hashPassword(PPassword)
    for User in readCredentials():
        if User[1] == PUsername and User[2] == Hashed:
            return True
    return False


def viewProfile(PUsername: str) -> list:
    for User in readCredentials():
        if User[1] == PUsername:
            return User
    return []


def change_password(PUsername: str, PNewPassword: str) -> None:
    Credentials = readCredentials()
    for User in Credentials:
        if User[1] == PUsername:
            User[2] = hashPassword(PNewPassword)
    saveCredentials(Credentials)
    return None
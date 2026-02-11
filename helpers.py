import uuid

def email():
    return f"test_{uuid.uuid4().hex}@gmail.com"

def incorrect_email():
    return f"test_{uuid.uuid4().hex}"
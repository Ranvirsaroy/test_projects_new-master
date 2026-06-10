import re
from typing import Dict, List

class LoginForm:
    MIN_PASSWORD_LENGTH = 8
    MAX_PASSWORD_LENGTH = 8

    def __init__(self):
        self.error: List[str] = []

        def validate_email(self, email: str) -> bool:
            if not email:
                self.errors.append("Email is required.")
                return False

            
        
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(pattern, email):
            self.errors.append("Invalid email format. Please try again")
            return False
        return True
    
    def validate_password(self, password: str) -> bool:
        if not password:
            self.errors.append("Password is required.")
            return False
        
    if len(password) < self.MIN_PASSWORD_LENGTH:
        self.errors.append()

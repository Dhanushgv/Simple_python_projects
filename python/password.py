import random
import string

class PasswordTool:
    
    def generate_password(self, length):
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ""

        for _ in range(length):
            password += random.choice(chars)

        return password

    def check_strength(self, password):
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in string.punctuation for c in password)

        if len(password) < 6:
            return "Weak"
        elif has_upper and has_lower and has_digit and has_special:
            return "Strong"
        else:
            return "Medium"


pt = PasswordTool()

pwd = pt.generate_password(10)
print("Generated Password:", pwd)

print("Strength:", pt.check_strength(pwd))
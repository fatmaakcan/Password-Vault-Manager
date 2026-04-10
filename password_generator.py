import random
import string

class PasswordGenerator:
    
    def generate_password(self):
        
        character_pool=string.ascii_letters+string.digits
        password=""
        for i in character_pool:
            i=random.choice(character_pool)
            password+=i
            if len(password)==10:
                break

        return password
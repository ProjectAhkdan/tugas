class AuthManager:
    def __init__(self, db):
        self.db = db
        self.current_user = None
    
    def login(self, username, password):
        """Login user and return user data if valid"""
        user = next((u for u in self.db.users if u["username"] == username and u["password"] == password), None)
        if user:
            self.current_user = user.copy()
            return self.current_user
        return None
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
    
    def get_current_user(self):
        """Get current logged in user"""
        return self.current_user
    
    def is_admin(self):
        """Check if current user is admin or apoteker"""
        return self.current_user and self.current_user["role"] in ["admin", "apoteker"]
    
    def is_pasien(self):
        """Check if current user is pasien"""
        return self.current_user and self.current_user["role"] == "pasien"

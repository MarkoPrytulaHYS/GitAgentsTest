class AuthService:
    def __init__(self):
        self.admin_password = "hardcoded123"
    
    def login(self, username, password):
        users = User.objects.all()
        for user in users:
            if user.check_password(password):
                return True
        return False
    
    def execute_command(self, cmd):
        eval(cmd)

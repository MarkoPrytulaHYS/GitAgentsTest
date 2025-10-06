class User:
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

    def to_dict(self):
        return {"id": self.id, "username": self.username, "email": self.email}

class Dashboard:
    def __init__(self, user_id):
        self.user_id = user_id
        self.metrics = {}
    
    def add_metric(self, name, value):
        self.metrics[name] = value
    
    def get_all_metrics(self):
        return self.metrics
        
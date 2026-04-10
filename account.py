class Account:
    
    def __init__(self,site,username,password):
        self.site=site
        self.username=username
        self.password=password
    
    def display(self):
        print(f"Site: {self.site} | Username: {self.username} | Password: {self.password}")
    
    def to_file_format(self):
        return (f" {self.site},{self.username},{self.password}")

import errors

class PasswordManager:
    def __init__(self):
        self.accounts=[]
    
    def add_account(self,account):
            for acc in self.accounts:
                if acc.site.lower()==account.site.lower() and acc.username.lower()==account.username.lower():
                    raise errors.AccountIsInTheList("This account has already in the list!")
                
            self.accounts.append(account)
    
    def list_accounts(self):
        if not self.accounts:
            raise errors.AccountNotFoundError("Account not found!")

        for i in self.accounts:
            i.display()

    def find_account(self):
       
            accountName=input("For which app you want to check your account informations: ")
            for account in self.accounts:
                if accountName.lower()==account.site.lower():
                    account.display()
                    return
                
            raise errors.AccountNotFoundError("Account not found!")
    
    def delete_account(self):
        accountName=input("Name the account that you want to delete: ")
        for account in self.accounts:
            if accountName.lower()==account.site.lower():
                self.accounts.remove(account)
                return
        raise errors.AccountNotFoundError("Account not found!")

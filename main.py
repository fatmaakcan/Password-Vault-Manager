from password_manager import PasswordManager
from file_manager import FileManager
from password_generator import PasswordGenerator
from account import Account
import errors

password_manager=PasswordManager()
file_manager=FileManager()
password_generator=PasswordGenerator()

loaded_acc=file_manager.load_accounts()
password_manager.accounts=loaded_acc

while True:
    print("What do you want to do?")
    print()
    print("1.Add account")
    print("2.Generate random password")
    print("3.List the accounts")
    print("4.Find the password to the website")
    print("5.Delete the account")
    print("6.Exit")
    
    option=int(input("Choose an option:"))
    try:
        match option:
            case 1:
                site=input("Website: ")
                site=site.replace(",",".")
                username=input("Username: ")
                print("1.Generate your own password or\n2.Random generated password")
                option=int(input("1 or 2?"))
                if option==1:
                    password=input("Password") 
                else:
                    password=password_generator.generate_password()
                    print(f"Password: {password}")
            
                new_acc=Account(site,username,password)
                password_manager.add_account(new_acc)
                file_manager.save_accounts(password_manager.accounts)
            case 2:
                generated_password=password_generator.generate_password()
                print(f"Password: {generated_password}")
            case 3:
                password_manager.list_accounts()
            case 4:
                password_manager.find_account()
            case 5:
                password_manager.delete_account()
                file_manager.save_accounts(password_manager.accounts)
            case 6:
                file_manager.save_accounts(password_manager.accounts)
                break
    except errors.AccountNotFoundError as e:
        print(e)
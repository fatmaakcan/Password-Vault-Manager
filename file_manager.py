import account

class FileManager:
    def save_accounts(self,accounts_list):
        file=open("password.txt","w")
        for i in accounts_list:
            file.write(i.to_file_format()+"\n")
        file.close()
    
    def load_accounts(self):
        temp_list=[]
        try:
            file=open("password.txt","r")
            for i in file:
                parts=i.strip().split(",")
                if len(parts)==3:
                    new_account=account.Account(parts[0],parts[1],parts[2])
                    temp_list.append(new_account)
            file.close()
        except FileNotFoundError:
            print("There is no saved file.")
        return temp_list        
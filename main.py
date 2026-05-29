class CloudStorage:
    def __init__(self):
        self.files = {}

    def upload_file(self, file_name, file_content):
        self.files[file_name] = file_content

    def download_file(self, file_name):
        return self.files.get(file_name)

    def delete_file(self, file_name):
        if file_name in self.files:
            del self.files[file_name]

    def list_files(self):
        return list(self.files.keys())

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.storage = CloudStorage()

    def login(self, password):
        return self.password == password

    def upload_file(self, file_name, file_content):
        self.storage.upload_file(file_name, file_content)

    def download_file(self, file_name):
        return self.storage.download_file(file_name)

    def delete_file(self, file_name):
        self.storage.delete_file(file_name)

    def list_files(self):
        return self.storage.list_files()

class Cloud:
    def __init__(self):
        self.users = {}

    def register(self, username, password):
        self.users[username] = User(username, password)

    def login(self, username, password):
        user = self.users.get(username)
        if user and user.login(password):
            return user
        return None

cloud = Cloud()
while True:
    print("1. Ro'yxatdan o'tish")
    print("2. Tizimga kirish")
    print("3. Chiqish")
    choice = input("Tanlang: ")
    if choice == "1":
        username = input("Foydalanuvchi nomingiz: ")
        password = input("Parolingiz: ")
        cloud.register(username, password)
    elif choice == "2":
        username = input("Foydalanuvchi nomingiz: ")
        password = input("Parolingiz: ")
        user = cloud.login(username, password)
        if user:
            while True:
                print("1. Fayl yuklash")
                print("2. Fayl yuklab olish")
                print("3. Fayl o'chirish")
                print("4. Fayllar ro'yxati")
                print("5. Chiqish")
                choice = input("Tanlang: ")
                if choice == "1":
                    file_name = input("Fayl nomi: ")
                    file_content = input("Fayl mazmuni: ")
                    user.upload_file(file_name, file_content)
                elif choice == "2":
                    file_name = input("Fayl nomi: ")
                    print(user.download_file(file_name))
                elif choice == "3":
                    file_name = input("Fayl nomi: ")
                    user.delete_file(file_name)
                elif choice == "4":
                    print(user.list_files())
                elif choice == "5":
                    break
        else:
            print("Parol yoki foydalanuvchi nomi noto'g'ri")
    elif choice == "3":
        break 
    else:
        print("Tanlov noto'g'ri")
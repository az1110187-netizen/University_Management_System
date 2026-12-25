import sqlite3  
from pathlib import Path  


project_folder = Path(__file__).resolve().parent.parent

# تحديد المسار الكامل لقاعدة البيانات
db_path = project_folder / "DataBase" / "university.db"


def connect_db():  # تعريف دالة مسؤولة عن إنشاء اتصال بقاعدة البيانات

    connection = sqlite3.connect(db_path) 

    connection.row_factory = sqlite3.Row  

    connection.execute("PRAGMA foreign_keys = ON") 

    return connection  
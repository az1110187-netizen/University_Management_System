import sqlite3  # استيراد مكتبة SQLite للتعامل مع قاعدة البيانات
from pathlib import Path  # استيراد Path للتعامل مع مسارات الملفات

# تحديد المسار الرئيسي للمشروع
project_folder = Path(__file__).resolve().parent.parent

# تحديد المسار الكامل لقاعدة البيانات
db_path = project_folder / "DataBase" / "university.db"


def connect_db():  # تعريف دالة مسؤولة عن إنشاء اتصال بقاعدة البيانات

    connection = sqlite3.connect(db_path)  # إنشاء اتصال بقاعدة البيانات

    try:
        connection.row_factory = sqlite3.Row  # السماح بالوصول إلى الأعمدة بأسمائها
        connection.execute("PRAGMA foreign_keys = ON")  # تفعيل المفاتيح الأجنبية
        return connection  # إرجاع الاتصال للاستخدام
    except Exception:
        connection.close()  # إغلاق الاتصال إذا حدث خطأ
        raise  # إعادة إظهار الخطأ
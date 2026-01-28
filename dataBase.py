import json
import os
import pymongo
from pymongo.errors import ServerSelectionTimeoutError


class DataBase:
    def __init__(self, cache_path="db_cache.json"):
        self.cache_path = cache_path

        self.subjects = ["БМ01","ПМ08","ПМ09","ПМ10","ПМ11","ПМ12","ПМ13","ПМ14"]
        self.docs = []

        self.load_cache()

        self.try_update_from_mongo()

        self.students = len(self.docs)

    # ---------- JSON CACHE ----------
    def load_cache(self):
        if not os.path.exists(self.cache_path):
            self.docs = []
            return
        try:
            with open(self.cache_path, "r", encoding="utf-8") as f:
                self.docs = json.load(f)
        except Exception:
            self.docs = []

    def save_cache(self):
        try:
            with open(self.cache_path, "w", encoding="utf-8") as f:
                json.dump(self.docs, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print("Cache save error:", e)

    # ---------- MONGO UPDATE ----------
    def try_update_from_mongo(self):
        uri = "mongodb+srv://Jefton47:Jefton47@cluster0.lroo8oe.mongodb.net/"

        try:
            client = pymongo.MongoClient(uri, serverSelectionTimeoutMS=2000)
            client.admin.command("ping")  # проверка подключения

            db = client.test
            coll = db.new_users

            projection = {"_id": 0, "name": 1, "gender": 1, **{s: 1 for s in self.subjects}}
            self.docs = list(coll.find({}, projection))

            self.save_cache()
            print("✅ Mongo connected. Cache updated.")
        except ServerSelectionTimeoutError:
            print("⚠️ Mongo недоступна. Работаю из JSON кэша.")
        except Exception as e:
            print("⚠️ Ошибка обновления из Mongo:", e)
            print("Работаю из JSON кэша.")

    def get_average_scores(self):
        data = []
        for sub in self.subjects:
            values = []
            for doc in self.docs:
                v = doc.get(sub)
                if isinstance(v, (int, float)):
                    values.append(v)
            avg = sum(values) / len(values) if values else 0
            data.append(round(avg, 2))

        self.data = data  
        total_avg = sum(self.data) / len(self.data) if self.data else 0
        return round(total_avg, 2)

    def get_good(self):
        count = 0
        for doc in self.docs:
            ok = True
            for sub in self.subjects:
                v = doc.get(sub)
                if not isinstance(v, (int, float)) or v < 90:
                    ok = False
                    break
            if ok:
                count += 1
        return count

    def gender(self):
        male = 0
        women = 0
        for doc in self.docs:
            g = doc.get("gender")
            if g == "male":
                male += 1
            elif g == "women":
                women += 1
        return male, women

    def get_summary_table(self):
        rows = []
        for doc in self.docs:
            name = doc.get("name", "—")
            gender = doc.get("gender", "—")

            scores = []
            for sub in self.subjects:
                v = doc.get(sub)
                if isinstance(v, (int, float)):
                    scores.append(v)

            avg = round(sum(scores) / len(scores), 2) if scores else 0
            rows.append({"name": name, "gender": gender, "avg": avg})

        return rows

import pymongo

client = pymongo.MongoClient("mongodb+srv://Jefton47:Jefton47@cluster0.lroo8oe.mongodb.net/")
db = client.test
coll=db.new_users
client.admin.command("ping")

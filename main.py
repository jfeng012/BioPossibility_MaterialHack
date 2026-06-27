import os
from turingdb import TuringDB

host = os.getenv("TURINGDB_HOST", "http://localhost:6666")
client = TuringDB(host=host)

client.create_graph("my_graph")
client.set_graph("my_graph")

print("Connected to", host)
print("Loaded graphs:", client.list_loaded_graphs())

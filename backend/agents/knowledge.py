import chromadb

DOCS = [
    "VPN: Open the GlobalConnect app, sign in with your work email and press Connect.",
    "Password reset: Go to the self-service portal and click Forgot Password. The link lasts 15 minutes.",
    "WiFi: Join the network Office-Staff. Restart the laptop if it does not connect.",
    "Printer: Add the printer named Floor2-Printer from Windows settings.",
]

collection = chromadb.Client().get_or_create_collection("helpdesk")
collection.add(documents=DOCS, ids=[str(i) for i in range(len(DOCS))])

def search(question):
    found = collection.query(query_texts=[question], n_results=1)
    return " ".join(found["documents"][0])


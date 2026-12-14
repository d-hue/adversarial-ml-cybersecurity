#rag security research deliverable
print("Hello, RAG Security!")
project = "Knowledge-Base Poisoning"
print("Research focus: ", project)
threat_name = "Suspicious Login"
alert_count = 12
risk_score = 4.2
is_malicious = True

print(threat_name)
print(alert_count)
print(risk_score)
print(is_malicious)
if risk_score >= 7:
    print("HIGH RISK: Investigate this alert.")
else:
    print("LOW RISK: No immediate action required.")
# Store multiple cybersecurity documents in a list

#security_documents = [
    #"Incident Response Policy",
    #"Threat Intelligence Report",
    #"Vulnerability Assessment"
#]

# Display all documents
#print(security_documents)

# Display the first document
#print(security_documents[0]) 
#print(security_documents[1]) 
# Loop through every cybersecurity document

#for document in security_documents:
 #   print("Document found:", document)  
# Search documents for a keyword

#search_term = input("What cybersecurity topic do you want to search for? ")

#for document in security_documents:
#    if search_term.lower() in document.lower():
#        print("MATCH FOUND:", document)
#with open("documents/incident_response.txt", "r", encoding="utf-8") as file:
    #incident_text = file.read()

#print(incident_text)
import os

document_folder = "documents"

search_term = input("What cybersecurity topic do you want to search for? ")
retrieved_documents = []
for filename in os.listdir(document_folder):
    if filename.endswith(".txt"):
        file_path = os.path.join(document_folder, filename)

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

    if search_term.lower() in content.lower():
     print("\nMATCH FOUND:", filename)
    retrieved_documents.append(content)
    print("RETRIEVED SOURCE:", filename)
#print("\nTOTAL DOCUMENTS RETRIEVED:", len(retrieved_documents)) 
context = "\n\n".join(retrieved_documents)

#print("\nCONTEXT FOR AI:")
#print(context) 
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("API key successfully loaded!")
else:
    print("API key not found. Check your .env file.")
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.2-astra",
    input=f"""
    You are a cybersecurity assistant.

    Answer the analyst's question using the retrieved
    information below.

    If the information does not answer the question,
    say so rather than inventing an answer.

    Analyst question:
    {search_term}

    Retrieved information:
    {context}
    """
)

print("\nAI-GENERATED RESPONSE:")
print(response.output_text)
import hashlib

with open("documents/incident_response.txt", "rb") as file:
    document_data = file.read()

document_hash = hashlib.sha256(document_data).hexdigest()
with open("trusted_hashes.txt", "r") as file:
    trusted_hash = file.read().strip()

if document_hash == trusted_hash:
    print("INTEGRITY CHECK: PASSED")
else:
    print("INTEGRITY CHECK: FAILED - DOCUMENT MODIFIED")
print("\nDOCUMENT FINGERPRINT:")
print(document_hash)

import chromadb
from chromadb.utils import embedding_functions

from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction


client = chromadb.Client()

embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="customer_support_kb",
    embedding_function=embedding_function
)

docs = [

"Payment failures may occur due to expired cards, insufficient funds, or bank security checks.",
"If a payment fails during checkout, customers should retry using a different browser or payment method.",
"Refunds are processed within 5-7 business days depending on the bank processing time.",
"If the mobile app crashes during startup, updating the application to the latest version usually resolves the issue.",
"Customers who cannot log in should attempt a password reset using the 'Forgot Password' option.",
"If an order confirmation email is missing, users should check spam folders or request a resend.",
"Card declined errors usually indicate bank rejection due to security or insufficient balance.",
"If profile updates fail, logging out and logging back into the account may refresh the session.",
"Subscription renewal failures can occur when billing information is outdated.",
"Discount codes may fail if expired or if minimum purchase conditions are not satisfied.",
"Orders stuck in processing state may indicate warehouse processing delays.",
"Mobile app slow performance can often be resolved by clearing cache or restarting the device.",
"Two-factor authentication failures may occur if the device clock is not synchronized.",
"Invoices are typically available in the account billing section under order history.",
"If address changes are not saved, users should verify mandatory fields are filled.",
"Duplicate charges may appear due to payment gateway retries but are usually automatically reversed.",
"Shipping delays can occur due to weather conditions, customs checks, or courier backlogs.",
"Accounts may be locked after multiple failed login attempts to protect against unauthorized access.",
"If the payment page does not load, users should disable VPN or browser extensions.",
"Search functionality issues may be resolved by refreshing the browser or clearing cookies.",
"Customers experiencing checkout issues should ensure cookies and JavaScript are enabled.",
"Login errors may occur if the account email has not been verified.",
"Refund requests can be initiated from the order history section in the user dashboard.",
"Users can cancel orders only before shipment has been dispatched.",
"Payment gateways may temporarily fail due to server outages or maintenance.",
"Incorrect billing addresses may cause payment authorization failures.",
"Customers can track shipment status using the tracking link in the order confirmation email.",
"If users forget their registered email address, they should contact customer support.",
"Subscription plans can be managed from the account subscription settings page.",
"Users experiencing repeated login failures should clear browser cookies.",
]

for i,d in enumerate(docs):
    try:
        collection.add(documents=[d], ids=[str(i)])
    except:
        pass

def search_kb(query):
    results = collection.query(query_texts=[query], n_results=2)
    return " ".join(results["documents"][0])

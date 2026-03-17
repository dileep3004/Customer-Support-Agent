
import sqlite3

DB_PATH = "tickets.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS tickets (
        id TEXT PRIMARY KEY,
        issue TEXT,
        resolution TEXT
    )
    ''')

    sample = [

("TICKET-101","Payment failed during checkout","Clear cache and retry payment"),
("TICKET-102","Unable to login","Reset password from login page"),
("TICKET-103","Refund not received","Refunds take 5-7 business days"),
("TICKET-104","App crashes on startup","Update app to latest version"),
("TICKET-105","Order confirmation email missing","Check spam folder or resend confirmation"),
("TICKET-106","Card declined during payment","Verify card details or contact bank"),
("TICKET-107","Unable to update profile information","Logout and login again then retry"),
("TICKET-108","Subscription renewal failed","Update billing information"),
("TICKET-109","Discount code not working","Verify coupon validity and expiration"),
("TICKET-110","Order status stuck at processing","Wait 24 hours for fulfillment update"),
("TICKET-111","Mobile app slow performance","Clear app cache and restart device"),
("TICKET-112","Two-factor authentication not working","Re-sync authenticator app"),
("TICKET-113","Unable to download invoice","Use desktop browser to download invoice"),
("TICKET-114","Address update not saving","Ensure all mandatory fields are filled"),
("TICKET-115","Duplicate charge on credit card","Raise dispute and contact support"),
("TICKET-116","Shipping delay","Shipment delayed due to logistics issue"),
("TICKET-117","Account locked after multiple login attempts","Wait 30 minutes or reset password"),
("TICKET-118","Payment page not loading","Check internet connection or disable VPN"),
("TICKET-119","Product search returning no results","Clear browser cache and retry search"),
("TICKET-120","Unable to cancel order","Orders can only be cancelled before shipping"),
]
    for t in sample:
        try:
            c.execute("INSERT INTO tickets VALUES (?,?,?)", t)
        except:
            pass

    conn.commit()
    conn.close()

def get_ticket(ticket_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT issue,resolution FROM tickets WHERE id=?", (ticket_id,))
    row = c.fetchone()

    conn.close()

    if not row:
        return None

    return f"Issue: {row[0]} | Resolution: {row[1]}"

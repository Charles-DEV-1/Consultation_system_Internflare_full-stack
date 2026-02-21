from flask import Flask, request, jsonify
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
app.secret_key = "your-unique-secret-key"
# Home Page Route



# Contact Form Route from flask import request, jsonify

@app.route("/submit_contact", methods=["POST"])
def submit_contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")
    # Print to console (testing)
    print("New Message Received:")
    print(name, email, message)

    # Send Email
    send_email(name, email, message)
    return jsonify({
        "status": "success",
        "message": "Message sent successfully!"
    })


# Function to send email
def send_email(name, email, message):
    sender_email = "ozebochigozirimcharles2023@gmail.com"
    sender_password = "nqlu wzzz ijnr lckd"  # NOT normal password
    receiver_email = "ozebochigozirimcharles2023@gmail.com"

    msg = EmailMessage()
    msg["Subject"] = "New Contact Form Message"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(f"""
    You received a new message from your website:

    Name: {name}
    Email: {email}

    Message:
    {message}
    """)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)


if __name__ == "__main__":
    app.run(debug=True)

import resend
from save_to_excel import save_to_excel
resend.api_key = "re_3GoPZXi3_ByhFHJ2DxoZJ2UTqJPmf7o2B"
name = "Phanindra Kumar"
email = "muvvalaphanindrakumar@gmail.com"
save_to_excel(name, email)
resend.Emails.send({
    "from": "onboarding@resend.dev",
    "to": email,
    "subject": "Hello World",
    "html": f"<p>Hello {name}, your details have been received successfully!</p>"
})

print("Email sent and details saved to Excel.")
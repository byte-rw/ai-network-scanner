import nmap
from openai import OpenAI
import os
import ipaddress
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime
from reportlab.lib.utils import simpleSplit


client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

#Input I.P.
while True:
    try:
        scanTarget = str(ipaddress.ip_address(input("Please enter your target IP: ")))
        break
    except ValueError:
        print("Please enter a valid IP")
        continue

#Scanning Process
print(f"Starting scan for: {scanTarget}")

scanner = nmap.PortScanner()

scanner.scan(scanTarget, '1-1024')

results = []
for host in scanner.all_hosts(): #loops through all the machines that responded.

    for protocol in scanner[host].all_protocols(): #tells us is it like TCP or UDP

        for port in scanner[host][protocol].keys(): #tells us the port number

            state = scanner[host][protocol][port]['state'] #if its open or closed

            name = scanner[host][protocol][port]['name'] #shows the name

            results.append(f"Name: {name} | Port: {port} | The state is: {state}") #adds the scan into a list

scan_text = "\n".join(results) #merges all the text into one string (saves ai tokens)
print(scan_text)


#Calls OpenAI (ChatGPT (GPT-4o-Mini)
ai_response = client.chat.completions.create(
    model = "gpt-4o-mini",
    messages = [
        {"role": "system",
         "content": "Summarise the key security risks found in this scan in simple, non-technical language that anyone could understand. Keep it to one page."
         "Focus on the most important issues and what should be done about them."},
        {"role": "user", "content": scan_text}
    ]
)
print(ai_response.choices[0].message.content)

#Creates the report document and saves it in the downloads folder of the system
pdf_filename = os.path.join(os.path.expanduser("~"), "Downloads", "scan_report.pdf")

#Document Formatting
c = canvas.Canvas(pdf_filename, pagesize=A4)
width, height = A4

c.setFont("Helvetica-Bold", 20)
c.drawString(50, height - 50, "Network Scan Report")

c.setFont("Helvetica", 12)
c.drawString(50, height - 80, f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
c.drawString(50, height - 100, f"Target: {scanTarget}")

c.setFont("Helvetica-Bold", 14)
c.drawString(50, height - 130, "Scan Results:")

c.setFont("Helvetica", 11)
y = height - 150
for line in results:
    c.drawString(50, y, line)
    y -= 20

c.setFont("Helvetica-Bold", 14)
c.drawString(50, y - 10, "AI Analysis:")

c.setFont("Helvetica", 11)
y -= 30

for line in ai_response.choices[0].message.content.split("\n"):
    wrapped_lines = simpleSplit(line, "Helvetica", 11, width - 100)
    for wrapped_line in wrapped_lines:
        c.drawString(50, y, wrapped_line)
        y -= 20

c.save()
print(f"Report saved as {pdf_filename}")
# AI Network Scanner

## ⚠️ Warning

This is a learning project. **Only use it on machines you own or have written permission to test.** Scanning systems without permission may be illegal.

## About this project
A Python tool that uses Nmap to scan a machine and uses an AI model to create a basic report going over what the scan found..

I built this tool as part of a beginner project and tested it on an isolated home lab (kali linux) against a vulnerable machine (Metasploitable 2)

## What it does
1. Asks for your target IP
2. Scans port 1 to 1024 (using Nmap)
3. Sends the results to GPT-4o-mini and generates a simple non technical summary.
4. Saves a PDF for you to read over

## Technologies used
- **Python 3**
- **Nmap and python-nmap**
- **OpenAI API (gpt-4o-mini)**
- **ReportLab**
- **VirtualBox, Kali Linux, and Metasploitable 2** for testing


## How to run it

**I have not tested this on Mac and will update once I come around to doing so**
 
**1. Install Nmap** (the program itself, not just the Python library) if you are using Kali Linux like I did it will already be installed
 
**2. Install the Python libraries**
 
```
pip install python-nmap openai reportlab
```
  
**3. Set your OpenAI API key as an environment variable**
 
Linux:
 
```
export OPENAI_API_KEY="your-key-here"
```
 
Windows: search "environment variables" in the Start menu, 
open "Edit the system environment variables", click Environment Variables, and add a new user variable called "OPENAI_API_KEY" with your key as the value. 

(you can also do it through windows command prompt however thats not how I did it)
 
Restart your terminal or IDE.
 
**4. Run it**
 
```
python scanner.py

(python3 on linux)
```
 
Enter the IP address of the machine you want to scan. The report is saved as `scan_report.pdf` in your Downloads folder.
 
## Example output
 
The scanner finds the open ports:
 
```
Name: ftp | Port: 21 | The state is: open
Name: ssh | Port: 22 | The state is: open
Name: telnet | Port: 23 | The state is: open
...
```

## The building process
- Set up an isolated lab in VirtualBox. Kali is the attacker machine and Metasploitable 2 is the target.
  (They run on an internal network so the vulnerable machine is never exposed to my home network.)

- Started with a simple script (tutorial from google) that scanned a few ports on my own machine, then moved to looping over a whole port range.

- Learned how python-nmap stores its results (host, then protocol, then port) and looped through them to pull out its state and the service name.

- Added the OpenAI API call and tested different prompts. My first prompt gave long, technical answers, so I rewrote it to ask for a short summary that a non-technical person could follow.
  
- Used ReportLab to create the PDF report and fixed the text running off the page

- Added input validation for the target IP (the first build just scanned the ip that I put in the code)


(USE OF AI: I used AI to assist me with building this project to explain concepts and help me debug. I worked through each part making sure that I was able to explain clearly)

## Limitations for possible updates
- This program only scans port 1 to 1024 (there are over 60,000!)
- Could let the user pick the port range
- Add service version detection (-sV)
- The PDF doesn't continue onto a second page, so very long reports will go off the page



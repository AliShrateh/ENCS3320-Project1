ENCS3320 - Computer Networks
Project 1 - Socket Programming

Team Number: T046

==================================================
1. PROJECT DESCRIPTION
==================================================

This project implements a Network Diagnostic System
using TCP socket programming and a simple HTTP web server.

The system consists of:

1. TCP Server
2. TCP Client
3. HTTP Web Server

The TCP client sends network diagnostic commands to the
TCP server. The server executes the requested command,
returns the result to the client, records the request,
and makes the collected information available through
the HTTP web interface.

==================================================
2. TEAM MEMBERS
==================================================

Team Number: T046

Member 1:
Name: Ali
Student ID:1232775
Section:2

Member 2:
Name: Yusra
Student ID: 1210900
Section: 2

==================================================
3. PROJECT STRUCTURE
==================================================

config/
    Configuration loading and management modules.

core/
    Shared utilities, communication protocol,
    command definitions, and request validation.

server/
    TCP server, client handling, command execution,
    logging, and statistics.

client/
    TCP client and interactive menu.

web/
    HTTP server, routing, HTML pages, search,
    statistics, and log download.

logs/
    Automatically generated server log files.

data/
    Runtime/generated data if required.

screenshots/
    Screenshots demonstrating successful testing.

run_server.py
    Main entry point for starting the server.

run_client.py
    Main entry point for starting a client.

config.json
    Configuration file containing ports and
    other configurable parameters.

README.txt
    Project documentation and running instructions.

==================================================
4. CONFIGURATION
==================================================

TCP Server Port:
5900

HTTP Server Port:
6900

Team Number:
T046

The system reads configurable parameters from
config.json.

The configuration includes:

- TCP port
- HTTP port
- Log file location
- Maximum clients
- Default homepage

==================================================
5. REQUIREMENTS
==================================================

Python 3.x

The project uses standard Python libraries and
socket programming.

No external networking libraries are required.

==================================================
6. HOW TO RUN THE SERVER
==================================================

Open PowerShell in the project directory.

Run:

py run_server.py

The server should display messages similar to:

Loading configuration...
Logger initialized.
Statistics initialized.
TCP Server started on port 5900.
Waiting for client connections...
HTTP Server started on port 6900.

==================================================
7. HOW TO RUN THE CLIENT
==================================================

Open another PowerShell window in the project directory.

Run:

py run_client.py

When prompted for the Server IP, press ENTER
to use the default:

localhost

When prompted for the Server Port, press ENTER
to use:

5900

The client will then display the Network Diagnostic
System menu.

==================================================
8. NETWORK DIAGNOSTIC COMMANDS
==================================================

The client supports the following commands:

1. Ping Host
2. Trace Route
3. DNS Lookup
4. IP Configuration
5. Routing Table
6. ARP Table
7. Active TCP Connections
8. Exit

Examples:

PING:
google.com

TRACERT:
google.com

NSLOOKUP:
google.com

IPCONFIG:
No parameter required.

ROUTE:
No parameter required.

ARP:
No parameter required.

NETSTAT:
No parameter required.

==================================================
9. TCP COMMUNICATION
==================================================

The client communicates with the TCP server using
Python socket programming.

The server:

1. Creates a listening TCP socket.
2. Waits for client connections.
3. Accepts incoming clients.
4. Creates a separate thread for each client.
5. Receives requests.
6. Executes the requested network command.
7. Sends the result to the client.
8. Records the request in the server log.
9. Continues accepting new clients.

==================================================
10. MULTI-THREADED SERVER
==================================================

The TCP server supports multiple clients simultaneously.

A separate thread is created for every connected client.

Multiple clients can execute commands at the same time
without blocking the main server thread.

Example:

Client 1 -> PING google.com
Client 2 -> NSLOOKUP google.com
Client 3 -> NETSTAT

==================================================
11. LOGGING
==================================================

Every client request is automatically recorded.

Each log entry contains:

- Timestamp
- Client IP
- Client Port
- Requested Command
- Parameters
- Execution Time
- Result Status

The log file location is configured through config.json.

==================================================
12. HTTP WEB SERVER
==================================================

The HTTP server listens on port:

6900

Open the web interface using:

http://localhost:6900

The web interface contains:

Home
Dashboard
Command History
Statistics
Search
Download

==================================================
13. HOME PAGE
==================================================

The Home page displays:

- Team Number
- Student Names
- Student IDs
- Section Numbers
- Brief course/project description

==================================================
14. DASHBOARD
==================================================

The Dashboard displays:

- Number of executed commands
- Number of connected clients
- Last execution time
- Server uptime

==================================================
15. COMMAND HISTORY
==================================================

The Command History page displays all executed
commands in an HTML table.

The table contains:

- Time
- Client IP
- Command
- Parameter
- Execution Time
- Status

==================================================
16. STATISTICS
==================================================

The Statistics page displays:

- Most frequently used command
- Average execution time
- Total successful requests
- Total failed requests

==================================================
17. SEARCH
==================================================

The Search page allows searching previous commands by:

- Command type
- Hostname
- Client IP

==================================================
18. DOWNLOAD
==================================================

The Download page allows downloading the complete
server log file.

==================================================
19. HTTP STATUS CODES
==================================================

The HTTP server supports:

200 OK
400 Bad Request
403 Forbidden
404 Not Found

Custom error pages are displayed for undefined
or forbidden resources.

Examples:

404:
http://localhost:6900/invalid-page

403:
http://localhost:6900/config.json

==================================================
20. TESTING
==================================================

The system should be tested using:

1. PING
2. TRACERT
3. NSLOOKUP
4. IPCONFIG
5. ROUTE
6. ARP
7. NETSTAT

Multiple clients should also be tested simultaneously.

The screenshots directory contains evidence of:

- Server execution
- Client execution
- Network commands
- Multiple clients
- Web pages
- Statistics
- Search
- Download
- HTTP status codes

==================================================
21. TROUBLESHOOTING
==================================================

If the server does not start, verify that ports
5900 and 6900 are not being used by another process.

If the client cannot connect, make sure the server
is running first.

For local testing use:

Server IP:
localhost

TCP Port:
5900

HTTP Port:
6900

==================================================
22. SUBMISSION
==================================================

The complete project should be compressed into:

T046.zip

The ZIP file should contain the complete project
implementation, source code, configuration files,
logs, data, screenshots, and README.txt.

==================================================
END OF README
==================================================
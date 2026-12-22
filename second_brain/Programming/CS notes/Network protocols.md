---
type: concept
subject: CS notes
---
# Network protocols

Index: [[Programming/CS notes/index|CS notes]]

> [!abstract] ⁂
> Network communication is organised in **layers**: each layer offers a service to the one above and relies on the one below (e.g. HTTPS runs on TLS, which runs on TCP, which runs on IP). The OSI model names seven such layers; the table below lists them, then summarises common protocols with their layers and ports.

![[network_layers.png|560]]
*Figure: The Internet protocol stack in four layers (the OSI model splits them into seven): each layer uses the service of the one below and adds its own header on the way down. HTTPS is HTTP carried over TLS, which runs on TCP, over IP, over Ethernet or Wi-Fi.*

## Key idea

### OSI model: 7 layers

| # | Layer | Explanation | Function | Example |
|---|---|---|---|---|
| 1 | Physical | Handles the transmission of raw bit streams over a physical medium (cables, fiber, radio waves). | Converts digital data into electrical, optical, or radio signals. | Ethernet cables, Wi-Fi, Hubs |
| 2 | Data Link | Ensures reliable transmission of data frames between two nodes on the same network. | Error detection, frame synchronization, and MAC addressing. | Switches, Ethernet, PPP |
| 3 | Network | Responsible for routing packets from source to destination across multiple networks. | Logical addressing (IP), routing, packet forwarding. | Routers, IP protocol |
| 4 | Transport | Provides end-to-end communication and reliability between hosts. | Segmentation, error recovery, flow control. | TCP, UDP |
| 5 | Session | Manages sessions or connections between applications. | Establishes, maintains, and terminates sessions. | NetBIOS, RPC |
| 6 | Presentation | Translates, encrypts, or compresses data for the application layer. | Data formatting, encryption, compression. | SSL/TLS, JPEG, ASCII |
| 7 | Application | Provides network services directly to end-user applications. | High-level protocols for communication and resource sharing. | HTTP, FTP, SMTP, WebSocket |

### Protocol details

| Protocol | Layer | Function | Port | Example |
|---|---|---|---|---|
| **TCP/IP** | Network + Transport (TCP is Transport, IP is Network) | TCP provides reliable, ordered delivery of data. IP handles addressing and routing. | | Most internet communication. |
| **FTP** (File Transfer Protocol) | Application | Transfers files between client and server over TCP. | 21 | Uploading files to a web server. |
| **FTPS** (FTP Secure) | Application | FTP over SSL/TLS for encrypted file transfer. | 990 (implicit), 21 (explicit) | Securely transferring sensitive files. |
| **HTTPS** (HyperText Transfer Protocol Secure) | Application | HTTP over TLS/SSL for secure web communication. | 443 | Online banking, secure websites. |
| **SMTP** (Simple Mail Transfer Protocol) | Application | Sending and routing emails between servers. | 25, 587, 465 (SSL) | Sending email from Gmail to another provider. |
| **WebSocket** | Application | Full-duplex, persistent communication between client and server. | 80 (ws), 443 (wss) | Real-time chat applications, live stock updates. |

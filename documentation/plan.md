That is an ambitious and well-structured project. The key to success will be leveraging **Django Channels** for real-time signaling and **WebRTC** for the low-latency, peer-to-peer video streams. The split-screen functionality will primarily be a **frontend (JavaScript/HTML/CSS) task**, but the backend must provide the necessary data and events.

Here is a prompt for an architecture and information flow, which you can use as a high-level guide:

## 📐 Project Architecture and Flow Prompt

***

### 1. High-Level Architecture


Design a system based on **Django 6** and **WebSockets** (via **Django Channels**) that facilitates a two-person, real-time communication platform with a flexible, multi-panel display and integrated data capture.

* **Backend:** **Django 6** (ASGI deployment with **Daphne** or similar)
    * **Real-Time Layer:** **Django Channels** (using **`AsyncWebsocketConsumer`**) for signaling (e.g., chat, connection setup, screen layout updates, document sharing control).
    * **Channel Layer:** **Redis** for the channel layer to allow Consumers to communicate across instances and to manage per-room state.
    * **Video/Audio:** **WebRTC** (Web Real-Time Communication) for direct peer-to-peer media streams. The Django backend will only act as a **Signaling Server** for connection setup (Offer/Answer/ICE candidates).
    * **Data Persistence:** PostgreSQL or a suitable Django-supported database for user data, room session logs, captured notes, and exchange metadata.
* **Frontend:** HTML5, CSS (e.g., using Flexbox/Grid for layout), and **JavaScript** (specifically for WebRTC, WebSocket client, and UI logic).
    * **UI Framework:** A modern library (e.g., React, Vue, or a lighter approach like HTMX/Alpine.js for Django templates) to manage the complex, dynamic 4-panel layout.
* **Recording/Analysis Pipeline (Future):** A separate, asynchronous process (e.g., **Celery** with a message broker like Redis/RabbitMQ) will handle the long-running tasks of A/V recording processing and transcription.

### 2. Data Flow and Components

#### 2.1. Initial Connection and Signaling

1.  **Client 1 (C1) Connection:**
    * C1 loads the Django Room View (HTTP Request/Response).
    * C1's JavaScript initiates a **WebSocket connection** to the Django Channels Consumer (e.g., `/ws/room/<room_id>/`).
    * The `RoomConsumer` authenticates the user, adds them to a room-specific **Channel Group**, and registers their presence in the database/Redis.
2.  **WebRTC Signaling:**
    * C1 attempts to establish a WebRTC PeerConnection.
    * C1 generates an **SDP Offer** and sends it to the `RoomConsumer` via the WebSocket connection.
    * `RoomConsumer` relays the Offer to Client 2 (C2) using `channel_layer.group_send()`.
    * C2 responds with an **SDP Answer** via its own WebSocket connection, which the `RoomConsumer` relays back to C1.
    * Both clients exchange **ICE Candidates** (network addresses) via the `RoomConsumer` to find the best path for peer-to-peer video.
    * Once this exchange is complete, the **video and audio streams flow directly** between C1 and C2, bypassing the Django server (except for the initial signaling).

#### 2.2. Real-Time Exchange & Dynamic Layout

The frontend will manage the 4-panel split using a layout manager (e.g., a JavaScript library or custom logic based on CSS Grid/Flexbox).

| Panel Type | Data Source/Flow | Backend Role |
| :--- | :--- | :--- |
| **Video Stream** | WebRTC stream (Peer-to-Peer) | **Signaling Server** (via Channels) for connection setup. |
| **Text Chat** | WebSocket message (`C1` sends $\rightarrow$ `RoomConsumer` $\rightarrow$ `C2` group\_send) | `RoomConsumer` receives, timestamps, logs to DB, and broadcasts to room group. |
| **Notes Capture** | WebSocket message (`C1` sends $\rightarrow$ `RoomConsumer` $\rightarrow$ DB Save) | `RoomConsumer` receives, saves to a Django `Note` model, and optionally broadcasts a "note update" event to C2. |
| **Document/Image Share** | HTTP POST to Django View (for file upload) or WebSocket (for link/control signals) | Django View saves file; `RoomConsumer` broadcasts a control message to C2 to load the shared document into a panel. |
| **Layout Control** | WebSocket message (`C1` sends: `{ "type": "layout.update", "layout": "fullscreen_video" }`) | `RoomConsumer` receives, validates, saves the new preferred layout to DB, and broadcasts the new state to C2. |

**Database Models (Examples):**

* `Session`: Stores metadata (room ID, start/end time, participants).
* `Note`: Stores captured notes (related to `Session` and `User`).
* `Chat_Message`: Stores all chat exchange (related to `Session`).
* `Session_Log`: Stores all real-time events (layout changes, share events, disconnection).

#### 2.3. Recording and Future Analysis (The Next Step)

1.  **Recording:**
    * The frontend can record the local A/V stream (**MediaRecorder API**).
    * For a unified recording, an SFU (Selective Forwarding Unit) like Janus or Mediasoup is typically required, or the clients upload their individual streams/recordings after the session.
    * **Prompt Suggestion:** Clients record locally and upload the final A/V file (HTTP POST to a secure Django View) to a secure storage (e.g., AWS S3).
2.  **Asynchronous Processing:**
    * The Django View, upon receiving the uploaded A/V file, triggers an asynchronous task (e.g., **Celery task**).
    * **Celery Task 1 (Speech-to-Text):** Processes the A/V file to generate a full transcript, saving it to a new `Transcript` model linked to the `Session`.
    * **Celery Task 2 (Analysis):** Processes the `Transcript`, `Chat_Message`, and `Note` models to perform sentiment analysis, keyword extraction, and topic modeling, saving the results to an `Analysis` model.

This architecture uses the strengths of each technology: WebRTC for media, Django Channels for real-time signaling and application state synchronization, and traditional Django for HTTP requests, user management, and long-term data storage.

---
You can find an example of how to build a basic real-time video chat application with Django and WebRTC in this video: [Real Time Video Chat Tutorial Using Django and WebRTC](https://www.youtube.com/watch?v=MBOlZMLaQ8g).


http://googleusercontent.com/youtube_content/0

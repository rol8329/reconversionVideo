# Real-Time Communication Web Application

This is a web application built with Django that provides real-time communication features, including chat and video conferencing.

## Project Overview

The goal of this project is to create a multi-functional communication platform where users can register, log in, and interact with each other in real-time. The application includes both public and private chat rooms and a one-to-one video calling feature.

## Architecture

The application is built on the following technologies:

*   **Backend:**
    *   **Django:** A high-level Python web framework for rapid development.
    *   **Django Channels:** For handling WebSockets to enable real-time features like chat and video signaling.

*   **Frontend:**
    *   **Django Templates:** For rendering the user interface.
    *   **JavaScript:** For handling client-side logic, especially for the chat and video conferencing features.
    *   **WebRTC:** For enabling peer-to-peer video and audio communication directly in the browser.

*   **Database:**
    *   **SQLite:** The default Django database, suitable for development and small-scale applications.

## Features Implemented

*   **User Authentication:**
    *   User registration, login, and logout functionality.

*   **Real-Time Chat:**
    *   **Public Chat Rooms:** Users can join public chat rooms (e.g., "general").
    *   **Private Messaging:** Users can initiate private, one-to-one chats with other users.

*   **Video Conferencing:**
    *   **User Selection:** A user can select another online user to initiate a video call.
    *   **Real-Time Video/Audio:** The application uses WebRTC for peer-to-peer video and audio communication, with Django Channels acting as the signaling server.

## User Workflow

1.  **Registration and Login:**
    *   A new user can create an account by providing a username and password.
    *   Registered users can log in to access the application's features.

2.  **Chat:**
    *   After logging in, the user can navigate to the "Chat" section.
    *   From there, they can choose to enter a public chat room or select a user to start a private conversation.

3.  **Video Call:**
    *   The user can go to the "Video Call" section.
    *   A list of other registered users is displayed. The user can click on a username to start a video call.
    *   The recipient of the call will be notified and can accept or decline the call.

## What Remains to Be Done

This project is a solid foundation, but there are several areas for improvement and future development:

*   **UI/UX Enhancements:** The current user interface is functional but basic. A significant improvement would be to create a more modern and intuitive design.
*   **Scalability:**
    *   For a production environment, it is recommended to switch from SQLite to a more robust database like PostgreSQL.
    *   Replace the in-memory channel layer with a more scalable solution like Redis.
*   **Deployment:** Create a comprehensive guide for deploying the application to a production server (e.g., using Docker, Gunicorn, Nginx).
*   **Testing:** Implement a full suite of unit and integration tests to ensure the application's stability and reliability.
*   **Advanced Features:**
    *   **Group Video Calls:** Extend the video conferencing feature to allow calls with multiple participants.
    *   **File Sharing:** Add the ability for users to share files in chat rooms.
    *   **Message Persistence and History:** Improve the way chat messages are stored and allow users to view their chat history.
    *   **User Presence:** Show the online/offline status of users.

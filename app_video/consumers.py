import json
from channels.generic.websocket import AsyncWebsocketConsumer

class VideoChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = 'video-chat'

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive(self, text_data):
        data = json.loads(text_data)
        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name, {
                'type': 'video_chat_message',
                'data': data,
                'sender': self.channel_name
            }
        )

    # Receive message from room group
    async def video_chat_message(self, event):
        data = event['data']
        sender = event['sender']

        # Don't send the message back to the sender
        if self.channel_name != sender:
            await self.send(text_data=json.dumps(data))

import json

from .chatbot.chatbot import setup_chain, clear_session_history
from channels.generic.websocket import AsyncWebsocketConsumer
from django.contrib.auth.models import AnonymousUser

CHATBOT_NAME = "Assistant"
chain = setup_chain()

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        if self.scope["user"] != AnonymousUser():
            self.user_id = self.scope["user"].id
            await self.accept()
            print("Connected to " + str(self.user_id))
        else:
            self.user_id = "AnonymousUser"
            await self.close()
            print("Rejected " + str(self.user_id))

    async def disconnect(self, close_code):
        print("Disconnected from " + str(self.user_id))

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        if text_data_json["type"] == "message":
            message = text_data_json["message"]
            streaming = False

            try:
                # Stream the response
                async for chunk in chain.astream({'input': message},
                                                config={
                                                    "configurable": {"session_id": self.user_id}
                                                }):
                    
                    if ('answer' in chunk):
                        event = "on_parser_stream"
                        if (chunk['answer'] == ""):
                            if (streaming):
                                event = "on_parser_end"
                                streaming = False
                            else:
                                event = "on_parser_start"
                                streaming = True
                        
                        await self.send(text_data=json.dumps({
                            'name': CHATBOT_NAME,
                            'event': event,
                            'message': chunk['answer'],
                        }))
            except Exception as e:
                print(e)
        elif text_data_json["type"] == "reset":
            clear_session_history(self.user_id)
            print("Session history cleared for " + str(self.user_id))
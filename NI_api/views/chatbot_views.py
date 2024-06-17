from ..chatbot.chatbot import setup_chain, clear_session_history
from channels.generic.websocket import AsyncWebsocketConsumer
import json

CHATBOT_NAME = "Assistant"
chain = setup_chain()

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.session_id = "1"
        await self.accept()
        print("Connected to " + str(self.session_id))

    async def disconnect(self, close_code):
        clear_session_history(self.session_id)
        print("Disconnected from " + str(self.session_id))

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json["message"]
        streaming = False

        try:
            # Stream the response
            async for chunk in chain.astream({'input': message},
                                            config={
                                                "configurable": {"session_id": self.session_id}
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
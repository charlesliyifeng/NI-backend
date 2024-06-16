from ..chatbot.chatbot import setup_chain, clear_session_history
from channels.generic.websocket import AsyncWebsocketConsumer
import json

chain = setup_chain()

class ChatConsumer(AsyncWebsocketConsumer):
    session_id = "1"

    async def connect(self):
        await self.accept()

    async def disconnect(self, close_code):
        clear_session_history(self.session_id)

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json["message"]

        try:
            # Stream the response
            async for chunk in chain.astream_events({'input': message},
                                                    version="v1", 
                                                    include_names=["Assistant"],
                                                    config={
                                                        "configurable": {"session_id": self.session_id}
                                                    }):
                if chunk["event"] in ["on_parser_start", "on_parser_stream"]:
                    await self.send(text_data=json.dumps(chunk))

        except Exception as e:
            print(e)
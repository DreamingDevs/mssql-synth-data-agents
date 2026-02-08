import asyncio
from agent_framework import ChatAgent
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import AzureCliCredential

async def main():
    # 1. Setup the Azure OpenAI Client (Factual & Secure)
    # This automatically picks up your 'az login' credentials
    chat_client = AzureOpenAIChatClient(
        credential=AzureCliCredential()
    )

    # 2. Create the Surveyor Agent
    # Note: 'ChatAgent' is the correct class name in the 2026 SDK
    surveyor = ChatAgent(
        name="Surveyor",
        chat_client=chat_client,
        instructions="You are a data architect assistant specializing in SQL schema discovery."
    )

    print(f"✅ {surveyor.name} Agent initialized successfully!")

if __name__ == "__main__":
    asyncio.run(main())
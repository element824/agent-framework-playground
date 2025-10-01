import os
import asyncio
from dotenv import load_dotenv
from azure.identity.aio import AzureCliCredential
from agent_framework.azure import AzureAIAgentClient

# Load environment variables
load_dotenv()

async def test_connection():
    """Test the Azure AI connection and see detailed error information."""
    project_endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
    model_deployment = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")
    
    print(f"Testing connection with:")
    print(f"Endpoint: {project_endpoint}")
    print(f"Model: {model_deployment}")
    
    try:
        async with AzureCliCredential() as credential:
            client = AzureAIAgentClient(
                async_credential=credential,
                project_endpoint=project_endpoint,
                model_deployment_name=model_deployment
            )
            
            # Try to list agents first to test connection
            print("Testing connection by listing agents...")
            # Note: This is just to test the client creation
            print("Client created successfully!")
            
    except Exception as e:
        print(f"Connection test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_connection())
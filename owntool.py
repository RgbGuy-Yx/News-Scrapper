from langchain.tools import tool



@tool
def get_greeting(name : str) -> str:
    """Generate a Greeting message for the user."""
    return f"Hello {name}, Welcome to the AI World" 


result = get_greeting.invoke({"name":"Yuvraj"})
print(result)
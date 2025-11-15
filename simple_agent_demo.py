# simple_agent_demo.py

def chatbot_agent(query):
    responses = {
        "hello": "Hello! How can I assist you today?",
        "help": "Sure, tell me what task you want me to do.",
        "status": "All automation systems are working smoothly!"
    }
    return responses.get(query.lower(), "I'm here to help with business tasks.")

def workflow_agent(task):
    if task == "report":
        return "Daily business report generated successfully."
    elif task == "email":
        return "Email sent to the operations team."
    return "Task completed using basic automation."

print(chatbot_agent("hello"))
print(workflow_agent("report"))

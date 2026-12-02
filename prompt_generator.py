role = input("Enter AI role: ")
task = input("Enter task: ")
context = input("Enter context: ")
output = input("Enter desired output format: ")

prompt = f"""
Act as a {role}.

Task:
{task}

Context:
{context}

Output format:
{output}

Provide an accurate, clear, and detailed response.
"""

print("\nGenerated Prompt:\n")
print(prompt)

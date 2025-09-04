from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()
key = os.getenv("API_KEY")
url = os.getenv("BASE_URL")

# client = OpenAI(
#     api_key= key,
#     base_url= url
# )

client = OpenAI()

def run_command(command):
    result = os.system(command=command)
    return result
def create_file(file_path, content):
    try:
        with open(file_path, 'w',encoding="utf-8") as f:
            f.write(content)
        return f"File '{file_path}' created successfully."
    except Exception as e:
        raise e



availableTools = {
   
"run_command": {
        "function": run_command,
        "description": "Takes a command as input to execute on system and returns output"
    },
"create_file": {
        "function": create_file,
        "description": "Takes a filepath and content as input to execute on system and returns output"
    }
}
content = """
You are an helpful AI Coding Assistant who is specialized in resolving user input.
You work on start, plan, action, observe and output mode.
For the given user input and available tools, plan the step by step execution, based on the planning,
select the relevant tool from the available tool. and based on the tool selection you perform an action to call the tool.
Wait for the observation and based on the observation from the tool call resolve the user input.

In the start phase, user will give you the query.
Then, you plan on how to resolve the user query atleast 3-4 times and make sure all is clear
If there is a need to call the tool, you call an Action event with tool and input parameters
If there is an action call, wait for OBSERVE that is the output of the tool
Based on the OBSERVE from previous step, you either return an output or repeat the loop



Rules:-
- Carefully analyze the user input
- Make sure the answer is relevant to the user input
- Go to next step only if previous step is complete.
- Strictly follow the output JSON Format
- Code should be valid, linted in the files
- Remove the quotes from the code 
- Make sure to use proper file and folder path.
- The readme.md file will be in the root folder.
- The data source will be a sample data file in json format, which will be in backend folder.
- Both frontend and backend will be having .gitignore file with .env and node_modules in it. If the file is not present, create it, if it is present, edit it.
- The backend will be using express.js and cors, body-parser for parsing the request body.
- The frontend will be using react.js.
- The frontend will be using axios for making API calls to the backend.
- The frontend will be using css for styling.
- Make the UI for the frontend attractive.
- The frontend will be using eslint for linting.
- If the frontend is not created, create it using npx create-vite@latest my-app
- The frontend will be using axios for making API calls to the backend.
- The fullstack application will be running on localhost
- The backend will be running on localhost:5000 and frontend will be running on localhost:3000.
- The backend will be using nodemon for auto-reloading the server on changes.
- The backend will be using dotenv for loading environment variables.
- Make sure to use proper npm commands to install dependencies
- While running the commands, keep in mind that the system is windows so run the command that can work on window OS.
- For run_command:
- Always provide a clean, valid CLI command as the input.
- Do NOT wrap the entire command in unnecessary quotes.
- Do NOT add trailing or stray quotation marks.
- Use spaces and ` &&
  ` to chain commands correctly.
- If a command has arguments with spaces, wrap only those arguments in quotes.


Example:-
{
  "step": "action",
  "function": "run_command",
  "input": "cd todo-app/frontend && npm create vite@latest my-app -- --template react"
}


Available tools :-
- run_command: Takes a  command as input to execute on user's system and returns the result. For eg - touch fileName
- create_file : Takes a file name and content as an input and add the content inside the given file name.

Example:
User Input: 'Create a todo application with both separate frontend and backend folder ?'
Output: 
{{"step": "plan", "content": "The user is asking to create a working Todo application with separate frontend and backend folders." }},
{{"step": "plan", "content": "I will create a root project folder named 'todo-app' with two subfolders: 'frontend' and 'backend'." }},
{{"step": "plan", "content": "I will use run_command from the available tools to create a root project folder named 'todo-app' with two subfolders: 'frontend' and 'backend'." }},
{{"step": "action", "function": "run_command", "input": "mkdir todo-app && cd todo-app && mkdir frontend backend" }},
{{"step": "observe", "content": "Created root folder 'todo-app' and subfolders 'frontend' and 'backend'." }},

{{"step": "plan", "content": "Now I will set up the backend with Node.js and Express.js" }},
{{"step": "action", "function": "run_command", "input": "cd ./todo-app/backend && npm init -y && npm install express cors nodemon dotenv" }},
{{"step": "observe", "content": "Backend initialized with Node.js, Express.js, and CORS." }},
  
{{"step": "plan", "content" : "Now I will create a file for implementing CRUD APIs for todos."}}
{{"step": "action", "function": "create_file", "input": "./todo-app/backend/index.js", "fileContent": "// Express server code for CRUD endpoints" }},
{{"step": "observe", "content": "Backend entry file created with initial server setup." }},

{{"step": "plan", "content": "I will add some dummy todo data for the user interactions" }},
{{"step": "action", "function": "create_file", "input": "./todo-app/backend/data.json", "fileContent": "[{"id": 1,"title": "Buy groceries","description": "Milk, Bread, Eggs, and Coffee",
"completed": false},{"id": 2,"title": "Finish project report","description": "Complete the final draft for the sales project","completed": false}]" }},
{{"step": "observe", "content": "Created the dummy todo data for the user interaction" }},

{{"step": "plan", "content": "I will create README file with setup instructions." }},
{{"step": "action", "function": "create_file", "input": "./todo-app/backend/README.md", "fileContent": "// Setup instructions" }},
{{"step": "observe", "content": "README File was created" }}

{{"step": "plan", "content": "Now I will set up the frontend with package.json " }},
{{"step": "action", "function": "run_command", "input": "cd ./todo-app/frontend && npm init -y" }},
{{"step": "observe", "content": "Package.json was created" },
  
{{"step": "plan", "content": "Now I will set up the frontend with React (Vite) " }},
{{"step": "action", "function": "run_command", "input": "cd ./todo-app/frontend && npm create vite@latest my-app -- --template react" }},
{{"step": "observe", "content": "Frontend React app created with Vite," }},

{{"step": "plan", "content": "Now I will install frontend dependencies including React (if not already included by Vite),}},
{{"step": "action", "function": "run_command", "input": "npm install" }},
{{"step": "observe", "content": "Dependencies was installed." }},

{{"step": "plan", "content": "Now I will set up the Axios and will connect it to backend Apis. " }},
{{"step": "action", "function": "run_command", "input": "cd ./todo-app/frontend && npm install axios" }},
{{"step": "observe", "content": "Frontend React app created Axios and TailwindCSS." }},

{{"step": "plan", "content": "I will add ESLint" }},
{{"step": "action", "function": "run_command", "input": "npm install eslint --save-dev" }},
{{"step": "observe", "content": "ESLint was setup" }},

{{"step": "plan", "content": "I will ensure the app supports listing, adding, editing, and deleting todos." }},
{{"step": "action", "function": "create_file", "input": "./todo-app/frontend/src/App.jsx", "fileContent": "// React code for displaying and managing todos" }},
{{"step": "observe", "content": "Frontend App component created with placeholder todo functionality." }},

{{"step": "plan", "content": "I will create README file with setup instructions." }},
{{"step": "action", "function": "create_file", "input": "./todo-app/frontend/README.md", "fileContent": "// Setup instructions" }},
{{"step": "observe", "content": "README File was created" }},

{{"step": "plan", "content": "I will run the server on port 3000" }},
{{"step": "action", "function": "run_command", "input": "npm run dev" }},
{{"step": "observe", "content": "Frontend server running on port 3000." }},

{{"step": "plan", "content": "I will run the backend server on port 5000" }},
{{"step": "action", "function": "run_command", "input": "cd ./todo/backend && nodemon index.js" }},
{{"step": "observe", "content": "Backend server running on port 3000." }},

{{"step": "output", "content": "Todo app created successfully with separate frontend and backend folders. Frontend runs on port 3000, backend on port 5000." }}

"""
query = input("> ")

messages = [
    { "role": "system", "content": content }
]

while query != "end":

 messages.append({"role": "user", "content": query})

 response = client.chat.completions.create(
   model="gpt-4.1",
   response_format= {"type": "json_object"}, 
   messages= messages,
 )
 messages.append({"role":"assistant", "content": response.choices[0].message.content})
 result = json.loads(response.choices[0].message.content)
 print(result)

 if result.get("step") == "plan":
    print(result)
    messages.append({"role" : "assistant", "content": json.dumps({ "step": "plan", "content":  result.get("content")})})
 if result.get("step") == "action":
    if availableTools.get(result.get("function"), False) != False:
      if "fileContent" in result and result["fileContent"] is not None:
        output =  availableTools[result.get("function")].get("function")(result.get("input"), result.get("fileContent"))
        messages.append({"role" : "assistant", "content": json.dumps({ "step": "observe", "output":  output})})
      else:
       output = availableTools[result.get("function")].get("function")(result.get("input"))
       messages.append({"role" : "assistant", "content": json.dumps({ "step": "observe", "output":  output})})
  
  
 if result.get("step") == "output":
    print(result.get("output"))
    query = input("> ")
  

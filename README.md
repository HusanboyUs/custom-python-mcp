FastMCP:
https://gofastmcp.com/docs/getting-started/welcome

OFFICIAL MCP PYTHON SDK
https://github.com/modelcontextprotocol/python-sdk


RUN INSPECTOR

fastmcp dev inspector server.py


USEFUL VIDEO
https://www.youtube.com/watch?v=5xqFjh56AwM&list=WL&index=3


MCP REGISTERY
https://registry.modelcontextprotocol.io/docs
https://horizon.prefect.io/husanboyus/home

fastmcp run server.py	Runs the server over stdio
fastmcp run server.py --transport http --port 8000	Runs it over HTTP at /mcp
fastmcp run server.py --reload	Restarts it when you edit a file
fastmcp dev inspector server.py	Opens the MCP Inspector to try your tools
fastmcp dev apps server.py	Previews your tools' UI in the browser

Look at and call a server

Command	What it does
fastmcp list server.py	Lists tools (add --resources or --prompts for those)
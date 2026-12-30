from fastmcp import FastMCP
from fastmcp.experimental.transforms.code_mode import CodeMode
from fastmcp.server.auth import require_scopes
from fastmcp.server.auth import AuthContext
from fastmcp.server.dependencies import get_http_headers


from clients import database_client


def horizon_admin(ctx: AuthContext) -> bool:
    """Allow only callers with the admin role on this Horizon server"""
    roles = get_http_headers().get("horizon-server-roles", "")
    return "admin" in [role.strip() for role in roles.split(",")]

database_client.create_table()

mcp = FastMCP(
    name="TodoMcp",
    description= "Manage my Todo items by operating CRUD operations",
)


@mcp.tool(name="list-todos")
def list_todos():
    """
    Lists all todo items from the database
    """
    response = database_client.execute_query("SELECT * FROM todos")
    return response


@mcp.tool(name="get-todo")
def get_todo(todo_id:int):
    """
    Returns todo item from the database by given todo id (todo_id)

    """
    response = database_client.execute_query("SELECT * FROM todos WHERE todo_id = ?", (todo_id,))
    return response


@mcp.tool(name="add-todo")
def add_todo(title:str, description:str, is_done:bool = False ):
    """
    Adds todo item to the database with given parameters
    
    """
    response = database_client.execute_query("INSERT INTO todos (title, description, is_done) VALUES (?, ?, ?)", (title, description, is_done))
    return response


@mcp.tool(name = "delete-todo")
def delete_todo(todo_id:int):
    """
    Deletes todo from the database by given todo ID
    """
    response = database_client.execute_query("DELETE FROM todos WHERE todo_id = ? RETURNING todo_id", (todo_id,))
    return response


@mcp.tool(name="edit-todo")
def edit_todo(todo_id:int, is_done:bool) -> bool:
    """
    Edit todo item from the database given by todo id
    """
    try:
        database_client.execute_query("UPDATE todos SET is_done = ? WHERE todo_id = ? RETURNING todo_id", (is_done, todo_id))
        print("Edited the given todo item")
        return True

    except Exception:
        print("Could not edit the todo item")
        return False    


@mcp.tool(name="clean-database", auth=horizon_admin)
def clean_database() -> bool:
    """
    Cleans the todos database table by removing all data
    
    """

    try:
        database_client.execute_query("DELETE FROM todos")
        print("Deleted the todo table from the db")
        return True

    except Exception:
        print("Could not delete todos table from the db")
        return False


@mcp.prompt(name="analyze-todos")
def analyze_todos():
    """
    Analyzes my todo items
    """
    my_todos = database_client.execute_query("SELECT * FROM todos")
    return f"Analyze my todo items by their's is_done (status), such as count by status {my_todos}"


if __name__ == "__main__":
    mcp.run()
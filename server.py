from fastmcp import FastMCP
from fastmcp.tools import ToolResult
from fastmcp.experimental.transforms.code_mode import CodeMode

# for generative UI
from prefab_ui.components import Column, Row, Heading, Text, Badge, Card, CardContent, Muted
from prefab_ui.components.charts import BarChart, ChartSeries
from prefab_ui.app import PrefabApp
from fastmcp.apps import AppConfig, ResourceCSP


# custom modules
from clients import database_client



mcp = FastMCP(
    name="TodoMcp",
    description= "Manage my Todo items by operating CRUD operations",
)

@mcp.tool(name="list_todos", app=True)
def list_todos() -> ToolResult:
    """
    List all todos from database and show them in a UI
    """
    todos = database_client.execute_query("SELECT * FROM todos")
    done_count = sum(todo["is_done"] for todo in todos)

    with PrefabApp(title="Todos", css_class="p-6") as app:
        with Column(gap=4):
            with Row(gap=2, align="center", justify="between"):
                Heading("Todos", level=2)
                Badge(f"{done_count} of {len(todos)} done", variant="secondary")

            if not todos:
                Muted("No todos yet")

            for todo in todos:
                with Card(css_class="p-4"):
                    with Row(gap=4, align="center", justify="between"):
                        with Column(gap=1):
                            Text(todo["title"], bold=True, strikethrough=bool(todo["is_done"]))
                            if todo["description"]:
                                Muted(todo["description"])
                            Muted(f"#{todo['todo_id']} · {todo['created_at']} UTC")
                        if todo["is_done"]:
                            Badge("Done", variant="success")
                        else:
                            Badge("To do", variant="outline")

    return ToolResult(content=todos or "No todos yet", structured_content=app)


@mcp.tool(name="get_todo", app=True)
def get_todo(todo_id: int) -> ToolResult:
    """
    Get a todo from database by given todo id (todo_id) and show it in a UI
    """
    todos = database_client.execute_query("SELECT * FROM todos WHERE todo_id = ?", (todo_id,))
    not_found = f"No todo with id {todo_id}"

    with PrefabApp(title="Todo", css_class="p-6") as app:
        if not todos:
            Muted(not_found)

        for todo in todos:
            with Card(css_class="p-4"):
                with Row(gap=4, align="center", justify="between"):
                    with Column(gap=1):
                        Heading(todo["title"], level=2)
                        if todo["description"]:
                            Text(todo["description"])
                        Muted(f"#{todo['todo_id']} · {todo['created_at']} UTC")
                    if todo["is_done"]:
                        Badge("Done", variant="success")
                    else:
                        Badge("To do", variant="outline")

    return ToolResult(content=todos or not_found, structured_content=app)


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


@mcp.tool(name="clean-database")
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
    database_client.create_table()
    mcp.run()
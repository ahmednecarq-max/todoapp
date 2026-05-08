todos = []

def add_todo(title, priority="normal"):
    todos.append({"title": title, "priority": priority})
    print(f"Eklendi: {title} [{priority}]")

def list_todos():
    for i, todo in enumerate(todos):
        print(f"{i+1}. {todo['title']} [{todo['priority']}]")

add_todo("Market alışverişi", "yüksek")
add_todo("Kitap oku", "normal")
list_todos()

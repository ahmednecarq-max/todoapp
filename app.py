todos = []

def add_todo(title):
    todos.append({"title": title})
    print(f"Eklendi: {title}")

def list_todos():
    for i, todo in enumerate(todos):
        print(f"{i+1}. {todo['title']}")

add_todo("Market alışverişi")
add_todo("Kitap oku")
list_todos()

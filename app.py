
    if not title:
        return
    todos.append({"title": title, "priority": priority})

    for i, todo in enumerate(todos):

add_todo("Kitap oku", "normal")

def complete_todo(index):
        return
    todos[index]["completed"] = True
    print(f"Tamamlandı: {todos[index]['title']}")
def complete_todo(index):
        return
    todos[index]["completed"] = True
    print(f"Tamamlandı: {todos[index]['title']}")
complete_todo(0)
list_todo()

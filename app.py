def add_todo(title, priority="normal"):
    if not title:
        print("Hata: title boş olamaz!")
        return
    todos.append({"title": title, "priority": priority})
    print(f"Eklendi: {title} [{priority}]")

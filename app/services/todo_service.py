from fastapi import HTTPException
from app.config.database import todo_collection
from app.models.todo import Todo
from app.utils.todo_utils import todo_helper
from bson import ObjectId

class TodoService:

    @staticmethod
    async def create_todo(todo: Todo):
        result = await todo_collection.insert_one(todo.dict())
        saved_todo = await todo_collection.find_one({"_id": result.inserted_id})
        return todo_helper(saved_todo)


    @staticmethod
    async def get_todos():
        todos = []
        async for todo in todo_collection.find():
            todos.append(todo_helper(todo))
        return todos

    @staticmethod
    async def update_todo(todo_id: str, todo: Todo):
        try:
            object_id = ObjectId(todo_id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ObjectId")

        found_todo = await todo_collection.find_one({"_id": object_id})
        if not found_todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        updated_todo = await todo_collection.replace_one(
            {"_id": object_id},
            todo.dict()
        )

        if updated_todo.modified_count == 1:
            new_todo = await todo_collection.find_one({"_id": object_id})
            return todo_helper(new_todo)

        raise HTTPException(status_code=500, detail="Todo not updated")


    @staticmethod
    async def delete_todo(todo_id: str):
        await todo_collection.delete_one({"_id": ObjectId(todo_id)})

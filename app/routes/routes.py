from bson import ObjectId
from fastapi import APIRouter, HTTPException
from app.config.database import todo_collection
from app.models.todo import Todo
from app.utils.todo_utils import todo_helper
from app.services.todo_service import TodoService

router = APIRouter()

@router.post("/todo")
async def create_todo(todo: Todo):
    return await TodoService.create_todo(todo)


@router.get("/todos")
async def get_todos():
    return await TodoService.get_todos()


@router.get("/todos/{todo_id}")
async def get_todo(todo_id: str):
    found_todo = await todo_collection.find_one({"_id": ObjectId(todo_id)})
    return todo_helper(found_todo)

@router.put("/todos/{todo_id}")
async def update_todo(todo_id: str, todo: Todo):
    await TodoService.update_todo(todo_id,todo)

@router.delete("/todos/{todo_id}")
async def delete_todo(todo_id: str):
    await TodoService.delete_todo(todo_id)



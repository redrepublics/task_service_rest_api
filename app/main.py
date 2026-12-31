# Метод	Endpoint	Назначение
# GET	/health	Проверка доступности
# POST	/tasks	Создание задачи
# GET	/tasks	Получение всех задач
# GET	/tasks/{id}	Получение задачи
# PUT	/tasks/{id}	Изменение статуса
# DELETE	/tasks/{id}	Удаление задачи



from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Task
from app.schemas import TaskCreate, TaskResponse

Base.metadata.create_all(bind=engine)
app = FastAPI(title='Task Service')

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/tasks', response_model=TaskResponse)
def create_task(
        task: TaskCreate,
        db: Session = Depends(get_db)):

    new_task = Task(
        title=task.title,
        description=task.description,
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get('/tasks/{task_id}', response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail='Task not found')

    return task

@app.put('/tasks/{task_id}', response_model=TaskResponse)
def update_task(
        task_id: int,
        completed: bool,
        db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task not found')
    task.completed = completed
    db.commit()
    db.refresh(task)
    return task


@app.delete('/tasks/{task_id}')
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail='Task not found')
    db.delete(task)
    db.commit()

    return {'message': 'Task successfully deleted'}

@app.get("/")
def root():
    return {
        "service": "Task Service",
        "status": "running",
        "version": "1.0.0"
    }
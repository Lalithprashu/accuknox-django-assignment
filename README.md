# AccuKnox Django Trainee Assignment

## Setup

Python 3.10+ is recommended.

```bash
python -m venv venv
# Windows:
venv\\Scripts\\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations assignment
python manage.py migrate
python manage.py demo_signals
python manage.py test
```

## Question 1 — Are Django signals synchronous or asynchronous by default?

Django's normal synchronous signal dispatch calls synchronous receivers during `send()`. The receiver finishes before `send()` returns. Django also supports asynchronous receivers in modern versions, but ordinary synchronous receivers are the default behavior demonstrated here.

Run `python manage.py demo_signals`. The receiver's output appears before the command prints that `send()` has returned.

## Question 2 — Do signals run in the same thread as the caller?

In this demonstration, yes. The normal synchronous receiver runs in the caller's thread. Compare the printed caller and receiver thread IDs; they should match.

This answer is scoped to the synchronous receiver shown here. Async receivers have different execution behavior.

## Question 3 — Do signals run in the same database transaction as the caller?

A signal does not automatically start a separate transaction. In this demonstration, a synchronous `post_save` receiver writes to the database while the caller is inside `transaction.atomic()`. With the same database connection, that receiver write participates in the active transaction.

The command deliberately raises an exception inside `atomic()` and then verifies that both the original record and the receiver-created log were rolled back. It then demonstrates a successful transaction.

Database rollback cannot undo external side effects such as emails or HTTP requests. Use `transaction.on_commit()` for side effects that should happen only after a successful commit.

## Rectangle

```python
from assignment.rectangle import Rectangle

rectangle = Rectangle(10, 5)
for item in rectangle:
    print(item)
```

Output:

```text
{'length': 10}
{'width': 5}
```

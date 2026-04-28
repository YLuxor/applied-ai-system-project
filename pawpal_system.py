from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Optional, Tuple
from enum import Enum
from rag_system import retrieve_context


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


PRIORITY_ORDER = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}


@dataclass
class Pet:
    name: str
    species: str
    owner_name: str
    tasks: List["Task"] = field(default_factory=list)

    def __str__(self) -> str:
        return f"{self.name} ({self.species}) owned by {self.owner_name}"

    def add_task(self, task: "Task") -> None:
        task.pet = self
        self.tasks.append(task)


@dataclass
class Task:
    title: str
    duration_minutes: int
    priority: Priority
    pet: Optional[Pet] = None
    completed: bool = False
    frequency: str = "Once"
    start_time: Optional[datetime] = None

    def is_high_priority(self) -> bool:
        return self.priority == Priority.HIGH

    def mark_complete(self) -> Optional["Task"]:
        self.completed = True
        if self.frequency == "Daily":
            next_time = self.start_time + timedelta(hours=24) if self.start_time else None
            return Task(
                title=self.title,
                duration_minutes=self.duration_minutes,
                priority=self.priority,
                pet=self.pet,
                frequency=self.frequency,
                start_time=next_time,
            )
        return None


class Owner:
    def __init__(self, name: str):
        self.name = name
        self.pets: List[Pet] = []

    def add_pet(self, pet: Pet) -> None:
        self.pets.append(pet)

    def get_all_tasks(self) -> List[Task]:
        return [task for pet in self.pets for task in pet.tasks]


class Scheduler:
    def __init__(self, owner: Owner, total_available_time: int):
        self.owner = owner
        self.total_available_time = total_available_time
        self.plan: List[Task] = []
        self.rag_context: List[str] = []
        self.reasoning: List[str] = []

    def generate_plan(self) -> List[Task]:
        all_tasks = self.owner.get_all_tasks()

        task_names = " ".join([t.title for t in all_tasks])
        query = f"{task_names} available time {self.total_available_time} minutes"
        self.rag_context = retrieve_context(query)

        self.reasoning = []

        if self.rag_context:
            self.reasoning.append("PawPal+ used retrieved pet-care guidance to improve this plan.")
        else:
            self.reasoning.append("No matching guidance was found, so PawPal+ used default scheduling rules.")

        for task in all_tasks:
            title = task.title.lower()

            for c in self.rag_context:
                c_lower = c.lower()

                if "medication" in c_lower and "medication" in title:
                    task.priority = Priority.HIGH
                    task.start_time = datetime.now()
                    self.reasoning.append(
                        "Medication was prioritized because retrieved guidance says it should be consistent and high priority."
                    )

                if "feeding" in c_lower and "feeding" in title:
                    task.priority = Priority.HIGH
                    task.start_time = datetime.now() + timedelta(minutes=5)
                    self.reasoning.append(
                        "Feeding was scheduled early because retrieved guidance says feeding should happen consistently."
                    )

                if "indoor enrichment" in c_lower and "enrichment" in title:
                    task.priority = Priority.MEDIUM
                    self.reasoning.append(
                        "Indoor enrichment was included because retrieved guidance recommends enrichment when outdoor activity is limited."
                    )

                if "grooming" in c_lower and "grooming" in title:
                    task.priority = Priority.LOW
                    task.start_time = datetime.now() + timedelta(hours=3)
                    self.reasoning.append(
                        "Grooming was treated as lower priority because retrieved guidance says it is usually less urgent unless there is a health issue."
                    )

        sorted_tasks = sorted(
            all_tasks,
            key=lambda t: (
                t.start_time or datetime.max,
                PRIORITY_ORDER[t.priority]
            )
        )

        time_used = 0
        self.plan = []

        for task in sorted_tasks:
            if time_used + task.duration_minutes <= self.total_available_time:
                self.plan.append(task)
                time_used += task.duration_minutes
            else:
                self.reasoning.append(
                    f"{task.title} was skipped because it did not fit within the available {self.total_available_time} minutes."
                )

        return self.plan

    def filter_by_pet(self, pet_name: str) -> List[Task]:
        return [t for t in self.plan if t.pet and t.pet.name == pet_name]

    def detect_conflicts(self) -> List[Tuple[Task, Task]]:
        conflicts = []
        timed = [t for t in self.plan if t.start_time is not None]

        for i, a in enumerate(timed):
            a_end = a.start_time + timedelta(minutes=a.duration_minutes)
            for b in timed[i + 1:]:
                if b.start_time and b.start_time < a_end:
                    conflicts.append((a, b))

        return conflicts

    def get_reasoning(self) -> str:
        return "\n".join(self.reasoning)

from pawpal_system import Task, Pet, Owner, Scheduler, Priority


def run_owner_demo(owner, available_time):
    scheduler = Scheduler(owner, available_time)
    plan = scheduler.generate_plan()

    print(f"\n==============================")
    print(f"Schedule for {owner.name}")
    print(f"Available time: {available_time} minutes")
    print("==============================")

    print("\n--- Retrieved Pet-Care Guidance ---")
    if scheduler.rag_context:
        for item in scheduler.rag_context:
            print(f"- {item}")
    else:
        print("No specific guidance found. Using default planning rules.")

    print("\n--- Today's Schedule ---")
    for task in plan:
        pet_name = task.pet.name if task.pet else "Unknown pet"
        print(f"[{task.priority.value}] {task.title} for {pet_name} - {task.duration_minutes} mins")

    print("\n--- Why This Plan Was Chosen ---")
    print(scheduler.get_reasoning())


# Owner 1: Xaden
owner1 = Owner("Xaden")
dog1 = Pet("Mochi", "Dog", "Xaden")
cat1 = Pet("Luna", "Cat", "Xaden")

owner1.add_pet(dog1)
owner1.add_pet(cat1)

dog1.add_task(Task("Medication", 5, Priority.HIGH))
dog1.add_task(Task("Morning Walk", 20, Priority.HIGH))
dog1.add_task(Task("Grooming", 30, Priority.LOW))
cat1.add_task(Task("Feeding", 10, Priority.MEDIUM))

# Owner 2: Jordan
owner2 = Owner("Jordan")
dog2 = Pet("Buddy", "Dog", "Jordan")
cat2 = Pet("Milo", "Cat", "Jordan")

owner2.add_pet(dog2)
owner2.add_pet(cat2)

dog2.add_task(Task("Extra Playtime", 25, Priority.MEDIUM))
cat2.add_task(Task("Feeding", 10, Priority.HIGH))
cat2.add_task(Task("Grooming", 30, Priority.LOW))
cat2.add_task(Task("Indoor Enrichment", 15, Priority.MEDIUM))

# Run both demos
run_owner_demo(owner1, 35)
run_owner_demo(owner2, 60)
print_queue = [
    "Maths homework", 
    "Science project", 
    "English essay"
]

print("Print Queue: ", print_queue)

job = input("Enter document name: ")
print_queue.append(job)

if len(print_queue) > 0:
    current_job = print_queue.pop(0)
    print("Printing: ", current_job)
else:
    print("No job to print.")

urgent = input("Input an urgent job: ")
print_queue.insert(0, urgent)

index = int(input("Enter job index to cancel: "))

if 0 < index < len(print_queue):
    removed = print_queue.pop(index)
    print("Cancelled: ", removed)

print("\nWaiting Job")
for job in print_queue:
    print("-", job)

print("\nRemaining Jobs: ", len(print_queue))
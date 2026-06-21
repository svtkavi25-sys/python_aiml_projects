print("===================================")
print(" SMART AI CAMPUS SYSTEM ")
print("===================================")

print("\nSelect Module")

print("1. Supervised Learning")
print("2. Unsupervised Learning")
print("3. Reinforcement Learning")

choice = input("Enter your choice: ")


# SUPERVISED LEARNING
if choice == "1":

    print("\nOpening Supervised Learning Module...")

    exec(open("supervised/student_predictor.py").read())


# UNSUPERVISED LEARNING
elif choice == "2":

    print("\nOpening Unsupervised Learning Module...")

    exec(open("unsupervised/student_clustering.py").read())


# REINFORCEMENT LEARNING
elif choice == "3":

    print("\nOpening Reinforcement Learning Module...")

    exec(open("reinforcement/maze_solver.py").read())


else:

    print("Invalid Choice")
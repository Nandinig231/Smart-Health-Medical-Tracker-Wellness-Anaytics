import matplotlib.pyplot as plt

FILENAME = "health.txt"

# 🔹 Add Record
def add_record():
    data = input("Enter ID,Name,Age,Gender,Allergies,Medications,History: ")
    with open(FILENAME, "a") as f:
        f.write(data + "\n")
    print("Record Added!")

# 🔹 View Records
def view_records():
    try:
        with open(FILENAME, "r") as f:
            for line in f:
                print(line.strip())
    except:
        print("No Records Found!")

# 🔹 Search Record
def search_record():
    uid = input("Enter User ID: ")
    found = False
    with open(FILENAME, "r") as f:
        for line in f:
            if line.startswith(uid + ","):
                print("Record Found:", line.strip())
                found = True
    if not found:
        print("Record Not Found!")

# 🔹 Update Record
def update_record():
    uid = input("Enter User ID to Update: ")
    records = []

    with open(FILENAME, "r") as f:
        for line in f:
            if line.startswith(uid + ","):
                print("Enter New Details:")
                new_data = input("ID,Name,Age,Gender,Allergies,Medications,History: ")
                records.append(new_data + "\n")
            else:
                records.append(line)

    with open(FILENAME, "w") as f:
        f.writelines(records)

    print("Record Updated!")

# 🔹 Delete Record
def delete_record():
    uid = input("Enter User ID to Delete: ")
    records = []

    with open(FILENAME, "r") as f:
        for line in f:
            if not line.startswith(uid + ","):
                records.append(line)

    with open(FILENAME, "w") as f:
        f.writelines(records)

    print("Record Deleted!")

# 🔹 Wellness Analytics + ALL GRAPHS
def wellness_analytics():
    names = []
    ages = []
    genders = []

    try:
        with open(FILENAME, "r") as f:
            for line in f:
                data = line.strip().split(",")
                names.append(data[1])
                ages.append(int(data[2]))
                genders.append(data[3])

        if len(ages) > 0:
            print("Total Users:", len(ages))
            print("Average Age:", sum(ages)/len(ages))

            # 📈 Line Graph
            plt.figure()
            plt.plot(names, ages, marker='o')
            plt.title("Age Trend")
            plt.xlabel("Names")
            plt.ylabel("Age")

            # 📊 Bar Graph
            plt.figure()
            plt.bar(names, ages)
            plt.title("Age Distribution")
            plt.xlabel("Names")
            plt.ylabel("Age")

            # 🥧 Pie Chart (Gender)
            male = genders.count("Male")
            female = genders.count("Female")

            plt.figure()
            plt.pie([male, female], labels=["Male", "Female"], autopct='%1.1f%%')
            plt.title("Gender Distribution")

            # 📉 Scatter Plot
            plt.figure()
            plt.scatter(range(len(ages)), ages)
            plt.title("Age Scatter Plot")
            plt.xlabel("Index")
            plt.ylabel("Age")

            plt.show()

        else:
            print("No Data Available!")

    except:
        print("No Records Found!")

# 🔹 Main Menu
def main():
    while True:
        print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Analytics(Graphs) 7.Exit")
        ch = input("Enter choice: ")

        if ch == "1":
            add_record()
        elif ch == "2":
            view_records()
        elif ch == "3":
            search_record()
        elif ch == "4":
            update_record()
        elif ch == "5":
            delete_record()
        elif ch == "6":
            wellness_analytics()
        elif ch == "7":
            print("Exiting...")
            break
        else:
            print("Invalid Choice!")

main()

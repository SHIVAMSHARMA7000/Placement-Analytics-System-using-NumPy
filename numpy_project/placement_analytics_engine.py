import numpy as np

names = np.array([
    "Aman","Rahul","Priya","Sneha","Arjun",
    "Karan","Neha","Rohit","Anjali","Vikas",
    "Pooja","Aditi","Mohit","Riya","Saurabh",
    "Simran","Yash","Nitin","Ayush","Shreya"
])

cgpa = np.array([
    8.2,7.5,9.1,8.8,6.9,
    7.8,9.3,8.0,8.7,7.2,
    8.5,9.0,7.1,8.9,7.7,
    8.4,9.2,6.8,8.1,8.6
])

coding = np.array([
    78,65,95,88,50,
    72,98,80,85,60,
    82,93,55,90,70,
    79,96,52,76,84
])

aptitude = np.array([
    75,68,92,85,58,
    70,95,78,82,62,
    80,90,60,88,72,
    77,94,55,74,81
])

communication = np.array([
    80,70,88,90,65,
    72,85,78,82,68,
    79,87,66,84,74,
    81,86,60,75,83
])

package = np.array([
    8,5,18,14,3,
    7,22,9,12,4,
    10,17,4,15,6,
    9,20,3,8,11
])

# average package 
def avg_pkg():
    return np.mean(package)



# highest package 
def high_pkg():
    highest_package_index = np.argmax(package)
    return package[highest_package_index],names[highest_package_index]




# lowest package 
def low_pkg():
    low_pkg_index = np.argmin(package)
    return package[low_pkg_index],names[low_pkg_index]


# name of student who secured package greater than 10lpa

def get_name_10lpa():
    return names[package>10]


# gettting the average cpa

def avg_cpa():
    return np.average(cgpa)


# student who cgpa greater than 8 and coding is greater than 80

def smart_student():
    return names[(cgpa>8) & (coding>80)]

# count total student who get package more than 10

def count_more_than10():
    return np.count_nonzero(package>10)


# avg coding score of student who got more than 10 lpa

def avg_cs_more_thn10():
    return np.mean(coding[package>10])


# placement_score
def placement_score():
    return 0.4*coding+0.3*aptitude+0.3*communication


#
def predicted_pkg():
    return placement_score()/5


#  top 5 student by package

def get_top_5_by_pkg():
    idx = np.argsort((package))[::-1][:5]
    for i in  idx:
        print(f"{names[i]} : {package[i]}")

#  which has more impact on package
def more_impact():
    coding_impact = np.corrcoef((package,coding))[0,1]
    cgpa_impact = np.corrcoef((package,cgpa))[0,1]
    if(coding_impact>cgpa_impact):
        print("coding has more impact on package")
    else:
        print("cgpa has more impact on package")



def rank_list():
    idx = np.argsort(package)[::-1]
    for rank, i in enumerate(idx, start=1):
        print(f"Rank {rank}: {names[i]} - {package[i]} LPA")


def top_3_by_placement_score():
    score = placement_score()
    idx = np.argsort(score)[::-1][:3]

    for i in idx:
        print(f"{names[i]} : {score[i]:.2f}")


def full_student_report():
    score = placement_score()
    predicted = predicted_pkg()

    for i in range(len(names)):
        print(f"""
Name: {names[i]}
CGPA: {cgpa[i]}
Coding: {coding[i]}
Aptitude: {aptitude[i]}
Communication: {communication[i]}
Actual Package: {package[i]} LPA
Placement Score: {score[i]:.2f}
Predicted Package: {predicted[i]:.2f} LPA
""")

def menu():
    while True:
        print("""
1. Average Package
2. Highest Package
3. Lowest Package
4. Students Above 10 LPA
5. Top 5 Students by Package
6. Rank List
7. More Impact on Package
8. Top 3 by Placement Score
9. Full Student Report
10. Exit
""")

        choice = int(input("Enter choice: "))

        if choice == 1:
            print(avg_pkg())

        elif choice == 2:
            print(high_pkg())

        elif choice == 3:
            print(low_pkg())

        elif choice == 4:
            print(get_name_10lpa())

        elif choice == 5:
            get_top_5_by_pkg()

        elif choice == 6:
            rank_list()

        elif choice == 7:
            more_impact()

        elif choice == 8:
            top_3_by_placement_score()

        elif choice == 9:
            full_student_report()

        elif choice == 10:
            break

        else:
            print("Invalid choice")

menu()







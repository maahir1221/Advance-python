print("College Inquiry chatbot")
print("Enter Your Name")
name = input("User: ")
print("Hello", name, "! How may I help you today?")
print("1. Fee structure")
print("2. Admission")
print("3. Educational detail")
print("4. Enquiry form")
print("5. Fees payment")
print("6. Transportation")
print("7. Contact Us")

while True:
    user=input("User: ").lower()
    if user == "bye":
        print("Thanks for visiting!")
        break
    if user == "hello":
        print("Hello", name, "!")

    elif user == "fee structure" or user == "1":
        print("Bot: Fee structure is 75000 per sem")
        break

    elif user == "admission" or user == "2":
        print("Please fill out admission form for further queries, or contact us")
        user = input("User: ").lower()
        if user == "contact us":
            print("Please wait, connecting you to our staff")
            break

        else:
            break

    elif user == "educational detail" or user == "3":
        print("Our university provides wide range of courses for all fields, Technology, Management, Design, Law, get more info on: ")
        user = input("User: ").lower()
        if user == "technology":
            print("B.Tech in CSE, CSE-AI/ML, CSE-Cybersecurity")

        elif user == "design":
            print("B.Des in UI/UX, Animation, Cinematography")

        elif user == "law":
            print("B.Law in Law")

        elif user == "management":
            print("B.BA in Management")

        else:
            print("For more information please contact us.")

    elif user == "enquiry" or user == "4" or user == "enquiry form":
        print("Downloading.....")

    elif user == "fees payment" or user == "5":
        print("Pay your fees here")

    elif user == "transportation" or user == "6":
        print("Contact our transport head on xxxxxxxxxx")

    elif user == "contact us" or user == "7":
        print("Please wait, connecting you to our staff")

    else:
        break
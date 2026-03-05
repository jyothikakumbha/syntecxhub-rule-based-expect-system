def expert_system():
    print("Welcome to Simple Medical Concultent ")
    print("Answer with yes or no\n")
    
    fever = input("Do youu have fever? ").lower()
    cough = input("Do you have cough? ").lower()
    headache = input("Do you have headache? ").lower()
    body_pain = input(" Do you have body pain? ").lower()
    sneezing = input("Do you have sneezing? ").lower()
    
    print("\n--- Process regarding the information ---")
    
    if fever == "yes" and cough == "yes":
        print("Rule Matched: fever + Cough -> flu")
        print("Diagnosis: You may have Flu.")
        
    elif fever == "yes" and headache == "yes" and body_pain == "yes":
        print("Rule Matched: fever + headache + bodypain -> Dengue")
        print("Diagnosis: You may have Dengue.plese consult the Doctor.")
    
    elif sneezing == "yes" and cough == "yes":
        print("Rule Matched: sneezing = Cough -> common cold")
        print("Diagnosis: You may have Common Cold.")
    
    else:
        print("No matching rule found.")
        print("Diagnosis: Please consult a doctor.")

expert_system()
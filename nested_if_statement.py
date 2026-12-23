#Nested if statement - Control flow structure placed inside another if statement

# Face id will be obtained from Camera
face_id = False

#Parent control flow
if face_id == True:
    print("Face recognized, access granted")
else:
    #Nested if statement
    finger_print_id = True #Obtained from finger scanner
    if finger_print_id == True:
        print("Finger print recognized, access granted")
    else:
        print("Finger print and face id unrecognized, access denied")
finger_print_id = True
face_id = False

#and operator - Both face and finger id must be true to gain access
if finger_print_id == True and face_id == True:
    print("Access granted to the office")
else:
    print("Access denied, one security parameter is not accepted")


#or operator - either face or finger id must be true to gain access
if finger_print_id == True or face_id == True:
    print("Access granted to the office")
else:
    print("Access denied, all security parameter are not accepted")
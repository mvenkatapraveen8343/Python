#Raise
'''
    raise is the keyword that is used to raise our own excepts based on our logic

    raise is used to define errors according to user logic
    with the help of predefined errors present in Python 
'''
'''
n= int(input("Enter a Positive number : "))

if n < 0:

    raise TypeError("You entered a Negative Number")

print(n)
'''
#Write logic to raise an exception as ValueError if user input does not contain @ symbol
#as we are validating email ID
'''
mail = input("Enter your E-Mail ID : ")

if not "@" in mail:

    raise ValueError("@ Missing. Please Provide a Valid E-Mail")

print(mail)
'''
import cv2

video_path = r"C:\Users\mvenk\OneDrive\Videos\Screen Recordings\Picked Fresh Project.mp4"
cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Video", frame)

    # Press 'q' to quit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()























import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
captura = cv2.VideoCapture(0)

while True:
    ret, frame = captura.read()

    if(ret != True):
        print('ERRO: Não foi possível capturar a câmera!!!')
        
        break

    cinza = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(cinza, scaleFactor=1.1, minNeighbors=4)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.imshow('Detector Facial', frame)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

captura.release()
cv2.destroyAllWindows()
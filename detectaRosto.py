import cv2
import serial  #para se comunicar com o esp32
import time

arduino = serial.Serial('COM6', 9600)  #porta do esp32 e frequencia(tem que ser a mesma frequencia do arduino ide
time.sleep(2)

camera = cv2.VideoCapture(0) #abre a webcam
if not camera.isOpened(): #verifica se a camera realmente abriu
    print("Erro: camera não encontrada.")
    exit()

detectaFace = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
while True:
    ret, frame = camera.read()
    if not ret:
        break


    imagemCinza = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #converte a imagem para cinza, funciona muito melhor para detectar

    rosto = detectaFace.detectMultiScale(
        imagemCinza,
        scaleFactor=1.08,
        minNeighbors=4,
        minSize=(35, 35)
    )

    for(x, y, l, a) in rosto:
        cv2.rectangle(frame, (x, y), (x + l, y + a), (255, 0, 0), 2)

    if len(rosto) > 0:
        arduino.write(b'1')  # Liga LED
    else:
        arduino.write(b'0')  # Desliga LED

    cv2.imshow("Camera", frame) #mostra a imagem processada em uma janela chamda camera
    if cv2.waitKey(1) & 0xFF == ord('f'): #apertar f para sair do programa
        break

camera.release()
cv2.destroyAllWindows()  #fecha as janelas do opencv
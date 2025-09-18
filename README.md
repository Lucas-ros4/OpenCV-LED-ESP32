# FaceLED-ESP32

Projeto que utiliza **OpenCV** e **ESP32** para detectar rostos através de uma câmera e acender LEDs correspondentes.  
O objetivo é criar uma interface simples entre visão computacional no computador e controle físico via ESP32.

https://github.com/user-attachments/assets/acd8bec6-d756-4d59-a1f3-9183d885530e
---

##  Funcionalidades

- Captura vídeo em tempo real da webcam usando OpenCV
- Detecta rostos em tempo real
- Acende LEDs no ESP32 quando um rosto é detectado
- Comunicação serial entre Python e ESP32
- Fácil adaptação para mais LEDs ou sensores

---



## 🔹 Materiais necessários

- ESP32 (ou Arduino compatível)
- LEDs e resistores
- Cabos de conexão
- Computador com Python 3.10(foi oque funcionou pra mim) e OpenCV instalado
- - Bibliotecas Python:
  - `opencv-python`
  - `pyserial`

---

##  Instalação

1. Instale as bibliotecas Python necessárias:

pip install opencv-python pyserial

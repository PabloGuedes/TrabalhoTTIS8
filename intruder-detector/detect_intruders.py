import cv2 # CV2 é o nome do módulo Python da biblioteca OpenCV, a mais usada no mundo para visão computacional.
from ultralytics import YOLO # ultralytics é o pacote Python que contém a implementação oficial dos modelos YOLOv8.

# carregando modelo YOLOv8 pré-treinado
model = YOLO("yolov8n.pt") 

# 0 = webcam padrão
VIDEO_SOURCE = 0

# Abre a captura de vídeo usando a webcam
cap = cv2.VideoCapture(VIDEO_SOURCE)

# Verifica se a câmera foi acessada corretamente
if not cap.isOpened():
    print("Erro ao acessar câmera.")
    exit()

print("Sistema iniciado. Pressione Q para encerrar.")

# Loop principal que roda enquanto a câmera estiver ativa
while True:
    # Lê um frame da câmera
    ret, frame = cap.read()
    if not ret:
        break

    # Executa a detecção de objetos no frame
    results = model(frame, conf=0.5)

    # Processa os resultados retornados pelo YOLO
    for r in results:
        for box in r.boxes:

            # Obtém o índice da classe detectada
            cls = int(box.cls[0])
            label = model.names[cls]  # Converte índice para nome

            # Filtra somente detecções da classe "person"
            if label == "person":
                # Coordenadas da caixa delimitadora
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])  # confiança da detecção

                # Desenha a caixa ao redor da pessoa detectada
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)

                # Escreve o texto "INTRUSO" acima da caixa
                cv2.putText(frame, f"INTRUSO ({conf:.2f})",
                            (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                            0.7, (0, 0, 255), 2)

                # Salva uma imagem da detecção
                cv2.imwrite("intruder_detected.jpg", frame)

                print("Intruso detectado!")

    # Exibe o frame com as detecções na tela
    cv2.imshow("Intruder Detector", frame)

    # Se o usuário pressionar a tecla "Q", o sistema encerra
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libera a câmera e fecha a janela quando o programa termina
cap.release()
cv2.destroyAllWindows()

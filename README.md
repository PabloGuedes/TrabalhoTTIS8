🛡️ Intruder Detector – YOLOv8 + OpenCV

Este projeto utiliza Visão Computacional para detectar intrusos (pessoas) em tempo real usando o modelo YOLOv8 e a biblioteca OpenCV (cv2).
Ao identificar uma pessoa, o sistema destaca a detecção no vídeo e salva automaticamente uma foto do intruso.

---
📌 Requisitos

Antes de rodar o projeto, você precisa ter instalado:

Python 3.11 ou superior

Pip configurado corretamente

Dependências listadas em requirements.txt

---
🛠️ Instalação das dependências

No terminal, dentro da pasta do projeto:

py -3.11 -m pip install -r requirements.txt

✔️ Verificando se tudo foi instalado corretamente

Execute no terminal:

py -3.11

E dentro do Python interativo:

import cv2
from ultralytics import YOLO

Se não aparecer erro, está tudo certo.

---
▶️ Como executar o detector de intrusos

No terminal, dentro da pasta do projeto:

py -3.11 detect_intruders.py

O sistema irá:

Abrir sua webcam automaticamente

Realizar detecção de pessoas em tempo real

Desenhar caixas vermelhas ao redor de cada intruso detectado

Salvar automaticamente uma imagem (intruder_detected.jpg) quando alguém for identificado

Exibir o vídeo processado em uma janela

---
❌ Para encerrar o programa:

Pressione:

Q

---
📷 Arquivo gerado automaticamente

Sempre que o sistema encontrar uma pessoa, ele cria:

intruder_detected.jpg → Foto capturada no momento da detecção

Esse arquivo aparece automaticamente na pasta do projeto.

---
📚 Bibliotecas usadas

🧠 YOLOv8 (Ultralytics)
Responsável pela detecção rápida e precisa de pessoas e objetos.

🎥 OpenCV (cv2)
Utilizada para:

Ler e exibir a webcam

Processar imagens

Desenhar caixas e textos na tela

Salvar fotos

---
🧪 Dificuldades encontradas durante o desenvolvimento

Durante a configuração, alguns problemas comuns podem ocorrer:

❗ cv2 não encontrado
Foi necessário reinstalar o OpenCV com:

pip install opencv-python

❗ ultralytics não encontrado
O problema foi resolvido com:

pip install ultralytics

❗ Python certo, pip errado (Às vezes o pip instala pacotes em outra versão do Python)
Isso foi resolvido usando:

py -3.11 -m pip install <pacote>

Assim garantimos que tudo foi instalado na versão correta.

---
📄 Sobre este projeto

Este projeto pode servir como base para:

Sistemas de vigilância

Automação residencial

Contagem de pessoas

Alarmes inteligentes

Segurança empresarial

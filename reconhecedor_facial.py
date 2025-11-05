import os
import time
from deepface import DeepFace

os.system('cls')

banco_de_dados = 'fotos'

if(os.path.exists(banco_de_dados) == False):
    print(f"\nERRO: A pasta '{banco_de_dados}' nao existe!")
    print("Por favor, crie uma pasta e coloque suas imagens lá.")
    
    exit()

else:
    if(len(os.listdir(banco_de_dados)) == 0):
        print(f"\nERRO: A pasta '{banco_de_dados}' esta vazia!")
        print(f"Adicione fotos a pasta '{banco_de_dados}' e tente novamente.")

        exit()


cerebro_detector = 'opencv'

print('Tudo pronto!\n'
    'Inicializando a câmera...')
time.sleep(1)

print('O DeepFace vai construir o banco de dados (pode demorar um pouco)...')
time.sleep(1)

print("Aperte 'Q' na janela da câmera para sair.\n")
time.sleep(1)

DeepFace.stream(
    db_path = banco_de_dados,
    detector_backend = cerebro_detector,
    enable_face_analysis = False
)

time.sleep(1)
print("\nCâmera encerrada!\n")
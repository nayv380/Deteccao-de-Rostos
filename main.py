"""
Módulo de Visão Computacional para Detecção Facial Batch.
Desenvolvido para processamento automatizado de múltiplos arquivos de vídeo.
Tecnologias: OpenCV, Haar Cascade, Python 3.
"""

import cv2
import os

def processar_pipeline_de_video():
    """
    Executa o pipeline de processamento: listagem, leitura, 
    pré-processamento (grayscale) e inferência de detecção facial.
    """
    
    # Inicialização do classificador pré-treinado (Haar Cascade)
    # Utilizamos o recurso integrado do OpenCV para localizar o diretório de modelos
    xml_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(xml_path)

    # Definição do diretório de entrada (Input Data)
    directory_path = "videos"

    if not os.path.exists(directory_path):
        print(f"[ERRO] Diretório '{directory_path}' não localizado no path raiz.")
        return

    # Filtragem de arquivos para garantir integridade do processamento (apenas MP4)
    video_files = [f for f in os.listdir(directory_path) if f.endswith(".mp4")]

    if not video_files:
        print("[AVISO] Nenhum dataset de vídeo (.mp4) encontrado para processamento.")
        return

    print(f"[STATUS] {len(video_files)} arquivos carregados no buffer.")

    for filename in video_files:
        full_path = os.path.join(directory_path, filename)
        capture = cv2.VideoCapture(full_path)

        print(f"[PROCESSANDO] Stream: {filename}")

        while capture.isOpened():
            # I/O: Captura do frame atual
            success, frame = capture.read()
            
            # Condição de saída: Fim do stream ou falha na leitura
            if not success:
                break

            # PRÉ-PROCESSAMENTO: Conversão para Gray Scale
            # Reduz a dimensionalidade (3 canais RGB -> 1 canal Gray) otimizando a performance do classificador
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            # INFERÊNCIA: Detecção Facial
            # scaleFactor=1.2: Compensação para rostos em diferentes profundidades
            # minNeighbors=10: Threshold de confiança elevado para mitigar falsos positivos (como mãos)
            detected_faces = face_cascade.detectMultiScale(
                gray_frame, 
                scaleFactor=1.2, 
                minNeighbors=10, 
                minSize=(60, 60)
            )

            # RENDERIZAÇÃO: Desenho de Bounding Boxes e Metadados
            for (x, y, w, h) in detected_faces:
                # Bounding Box (Verde, espessura 2)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # Labeling: Identificação da classe detectada
                cv2.putText(frame, "Pessoa", (x, y - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # HUD: Exibição de informações de execução em tempo real
            cv2.putText(frame, f"Arquivo: {filename}", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f"Deteccoes: {len(detected_faces)}", (20, 70), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # OUTPUT: Renderização da Janela de Exibição
            cv2.imshow("Sistema de Visão Computacional - Engenharia de Software", frame)

            # HANDLING: Interrupções de Teclado
            key_stroke = cv2.waitKey(1) & 0xFF
            if key_stroke == ord('q'): # Interrompe a execução total
                capture.release()
                cv2.destroyAllWindows()
                print("[INFO] Processamento abortado pelo usuário.")
                return
            if key_stroke == ord('n'): # Salta para o próximo vídeo da fila
                break

        # Release de memória do objeto de captura atual
        capture.release()

    # Finalização do pipeline e desalocação de recursos do sistema
    cv2.destroyAllWindows()
    print("[FINALIZADO] Todos os assets foram processados com sucesso.")

if __name__ == "__main__":
    processar_pipeline_de_video()
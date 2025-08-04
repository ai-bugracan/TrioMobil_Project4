import cv2 as cv
from datetime import datetime

def readVideo(path):
    video = cv.VideoCapture(path)
    width = int(video.get(cv.CAP_PROP_FRAME_WIDTH)) #Video çözünürlük ayarları
    height = int(video.get(cv.CAP_PROP_FRAME_HEIGHT))
    output = cv.VideoWriter("output_"+path,cv.VideoWriter_fourcc(*'avc1'), 30.0,(width,height)) #Çıktı videosunun ayarları

    while True:
        ret, frame = video.read() #Video framelerinin okunması

        if not ret: #Eğer frame kalmadıysa döngüyü sonlandırır
            break

        time = str(datetime.now()) #Cihaz zamanının çekilmesi
        cv.putText(frame, time,(0,100),cv.FONT_HERSHEY_TRIPLEX,1,(355,355,355),2) #Zamanın frame üzerine yazdırılması
        output.write(frame) #Çıktı videosunun yazdırılması
        
    output.release()
    video.release()
    cv.destroyAllWindows() #Açık olan tüm pencerelerinin kapatılması

paths = ["dog.mp4","jungle.mp4","tokyo.mp4"]
for path in paths:
    readVideo(path)

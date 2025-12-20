#converts the video to mp3
import os
import subprocess
files = os.listdir("Video")
for file in files:
    print(file)
    tutorial_number = file.split(".")[0].split("#")[1]
    file_name =  file.split(" _")[0]
    #my video name is -Jupyter Notebook _Tutorial#1
    #for split  with # it has two parts , left one is name with 0 index then right one is only number with 1 index
    print(tutorial_number,file_name)
    subprocess.run(["ffmpeg", "-i", f"Video/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])
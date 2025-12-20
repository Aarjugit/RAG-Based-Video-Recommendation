 # How to use this RAG AI Teaching assistant on your own data

 ## Step 1 -     Collect your videos
 Move all your video files to the video folder.
<img width="940" height="356" alt="image" src="https://github.com/user-attachments/assets/36303167-90d5-4dec-862e-29fe32054b66" />
<img width="921" height="853" alt="image" src="https://github.com/user-attachments/assets/7948fbdf-c042-4171-ae9b-53a1f70f765f" />
<img width="940" height="435" alt="image" src="https://github.com/user-attachments/assets/499c59e0-15ba-43e6-b63d-e6f6b1be5d5a" />
<img width="940" height="673" alt="image" src="https://github.com/user-attachments/assets/5ac9ca3d-cba2-4d59-b344-07f944477bab" />
<img width="828" height="729" alt="image" src="https://github.com/user-attachments/assets/87536dda-6911-4d6e-ab38-6a13c153aaa1" />

 ## Step 2 - Convert to mp3
 Convert all the video files to mp3 by running video_to_mp3.
 
<img width="940" height="452" alt="image" src="https://github.com/user-attachments/assets/1ebb69ba-2952-4ef7-85a3-40a0171a204b" />

 ##  Step 3 - Convert mp3 to json
 Convert all the mp3 files to json by running mp3_to_json.
 <img width="940" height="114" alt="image" src="https://github.com/user-attachments/assets/20634b0f-2def-4088-9f02-812b9812a6d8" />

<img width="940" height="371" alt="image" src="https://github.com/user-attachments/assets/f8326c3f-f2c4-43fd-8180-ba99555c2c02" />

<img width="940" height="274" alt="image" src="https://github.com/user-attachments/assets/bec5cef1-3e96-42a3-b25f-892d14ac9bab" />


 ## Step 4 - Convert the json files to Vectors
 Use the files preprocess_json to convert the json files to a dataframe with Embeddings and save it as a joblib pickle.
<img width="940" height="339" alt="image" src="https://github.com/user-attachments/assets/dbfa1d67-d99b-48e4-97cf-a56fd6028610" />

<img width="940" height="865" alt="image" src="https://github.com/user-attachments/assets/d523bb73-eb8e-4a1c-b74b-c8bcf7810b2c" />

<img width="940" height="936" alt="image" src="https://github.com/user-attachments/assets/468d6040-9eee-47ef-a9dd-9bcdd71be75e" />

<img width="940" height="746" alt="image" src="https://github.com/user-attachments/assets/ad3d113f-f9af-42bf-8cdd-e9b346f999cd" />

<img width="940" height="365" alt="image" src="https://github.com/user-attachments/assets/dab4ca91-5223-4fa3-acf7-0a1058638988" />

<img width="940" height="365" alt="image" src="https://github.com/user-attachments/assets/c15f8250-86fb-4eca-a5dc-7d0b2ac430b7" />


 ## Step 5 - Prompt generation and feeding to LLM

Read the joblib file load it into the memory. Then create a relevant prompt as per the user query and feed it to the LLM.

<img width="940" height="70" alt="image" src="https://github.com/user-attachments/assets/ed97d2f0-3833-4946-89e0-803096ee4280" />

<img width="940" height="217" alt="image" src="https://github.com/user-attachments/assets/877b36cf-3d74-4cbb-9cdb-4236bd3e3461" />

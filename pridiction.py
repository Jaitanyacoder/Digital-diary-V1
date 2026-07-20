import pandas as pd
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np
from tensorflow.keras.models import load_model
import pickle


emotions_code={
    "anger": [0, "./static/assets/emojis/Anger.png"],
    "fear": [1, "./static/assets/emojis/Empty.png"],
    "sadness": [2, "./static/assets/emojis/Sadness.png"],
    "love": [3, "./static/assets/emojis/Love.png"],
    "surprise": [4, "./static/assets/emojis/Enthusiastic.png"],
    "joy": [5, "./static/assets/emojis/Happiness.png"]
}



model = load_model('./static/assets/model_file/emotion_detection_model.h5')
with open('./static/assets/model_file/tokenizer.pkl', 'rb') as handle:
    tokenizer= pickle.load(handle)

def predict_emotion(text):
    sentence=[]
    sentence.append(text)
    seq= tokenizer.texts_to_sequences(sentence)
    padded = pad_sequences(seq, maxlen=100, padding="post", truncating="post")
    testing_padded = np.array(padded)
    prediction = model.predict(testing_padded ,verbose=0)
    print(prediction)

    emotion_index= np.argmax(prediction, axis=-1)
    print(emotion_index)
    
    for key, value in emotions_code.items():
        if value[0] ==emotion_index:
            emotion = key


    return emotion


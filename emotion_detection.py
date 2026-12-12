"""
Access Watson NLP APIs to analyze emotion
"""
import requests, json
# import (unittest.TestCase)

# Function receives text to process
def emotion_detector(text_to_analyze):
    # Points to API
    URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Dict to hold text
    payload = {"raw_document": {"text": text_to_analyze}}
    
    # Required headers for API request
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Sends POST request to the API
    response = requests.post(URL, json=payload, headers=headers)
    
    # Convert to json formatting
    formatted_response = json.loads(response.text)

    # Note output format, extract the scores, find highset score
    scores = formatted_response['emotionPredictions'][0]['emotion']
    dominant_emotion = max(scores, key=scores.get)

    # Append dominant emotion to dictionary
    scores['dominant_emotion'] = dominant_emotion

    # Return the formatted response
    return scores

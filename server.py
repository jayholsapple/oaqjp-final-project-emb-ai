"""
Starts a web app
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector", methods = ['GET'])
def emotion_analysis():
    """ Function to analyze emotions """
    # The java script gets from the URL 'textToAnalyze'
    text_to_analyze = request.args.get('textToAnalyze')

    # Check for error
    if text_to_analyze is None or text_to_analyze.strip() == "":
        return "Invalid text! Please try again!"

    # Call the detector
    response = emotion_detector(text_to_analyze)

    # Format output per specs & check for error
    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']}, and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )

@app.route("/")
@app.route("/home")
def render_index_page():
    """ Direct html to index """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

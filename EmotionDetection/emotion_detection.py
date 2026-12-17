
"""Detect emotions in customer feedback using Watson NLP."""
import json
import requests


def emotion_detector(text_to_analyze):
    """
    Detect emotions using Watson NLP and
    return the five emotion scores and
    the dominant emotion.
    """

    empty_result = {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None
    }

    if not text_to_analyze or not text_to_analyze.strip():
        return empty_result

    url = (
        "https://sn-watson-emotion.labs.skills.network"
        "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id":
        "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(
        url,
        json=input_json,
        headers=headers,
        timeout=15
    )

    if response.status_code == 400:
        return empty_result

    response.raise_for_status()

    formatted_response = json.loads(response.text)

    emotions = formatted_response[
        "emotionPredictions"
    ][0]["emotion"]

    emotion_scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"]
    }

    dominant_emotion = max(
        emotion_scores,
        key=emotion_scores.get
    )

    emotion_scores["dominant_emotion"] = dominant_emotion

    return emotion_scores
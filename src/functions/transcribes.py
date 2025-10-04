from openai import OpenAI
from youtube_transcript_api import YouTubeTranscriptApi
from dotenv import load_dotenv

from constants import AUDIO_TRANSCRIBE_MODEL, MEDIA_PATH

load_dotenv()

def fetch_youtube_transcript(video_id: str):
    """
    Fetch the transcript of a YouTube video by its ID.

    :param str video_id: The YouTube video ID. This is the part after "v=" in the URL.
    :return: The transcript text from the video.
    :rtype: str
    :raises Exception: If the transcript cannot be fetched.
    """
    try:
        client = YouTubeTranscriptApi()

        transcript_obj = client.fetch(video_id)
        transcript = [t.text for t in transcript_obj]

        return "".join(transcript)
    except Exception as e:
        raise Exception(f"Failed to fetch transcript for video ID {video_id}: {str(e)}")
    
def get_audio_transcription(audio_file_name: str) -> str:
    """
    Transcribes the audio file at the given path using OpenAI's Whisper model.

    :param str audio_file_name: The audio file name.
    :return: The transcribed text from the audio file.
    :rtype: str
    :raises Exception: If the transcription fails.
    """
    try:
        client = OpenAI()
        audio_file= open(f"{MEDIA_PATH}{audio_file_name}", "rb")
    
        transcription = client.audio.transcriptions.create(
            model=AUDIO_TRANSCRIBE_MODEL, 
            file=audio_file
        )

        return transcription.text
    except Exception as e:
        raise Exception(f"Failed to transcribe audio file {audio_file_name}: {str(e)}")
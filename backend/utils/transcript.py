import os
import re
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled

TRANSCRIPT_DIR = os.path.join("transcripts")
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)

def clean_transcript_text(text: str) -> str:
    """A simple function to clean up the transcript text."""
    # This can be expanded to remove filler words, etc.
    return re.sub(r'\s+', ' ', text).strip()

def get_transcript(video_id: str) -> str | None:
    """
    Fetches the English transcript for a YouTube video.
    It first tries the YouTubeTranscriptApi and falls back to yt-dlp.
    """
    # --- Primary Method: YouTubeTranscriptApi ---
    try:
        transcript_obj = YouTubeTranscriptApi().fetch(video_id , languages=['en'])
        transcript = transcript_obj.snippets

        text = "".join(item.text for item in transcript)
        print(f"✅ Transcript fetched successfully using YouTubeTranscriptApi for video ID: {video_id}")

        return text
    except (NoTranscriptFound, TranscriptsDisabled):
        print(f"⚠️ No English transcript found or transcripts disabled for {video_id}. Falling back to yt-dlp...")
    except Exception as e:
        print(f"An error occurred with YouTubeTranscriptApi: {e}. Falling back to yt-dlp...")

    # --- Fallback Method: yt-dlp ---
    try:
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        output_path = os.path.join(TRANSCRIPT_DIR, f"{video_id}.en.vtt")

        # Configure yt-dlp to only download subtitles
        ydl_opts = {
            'writesubtitles': True,
            'writeautomaticsub': True,
            'subtitleslangs': ['en'],
            'subtitlesformat': 'vtt',
            'skip_download': True,
            'outtmpl': os.path.join(TRANSCRIPT_DIR, '%(id)s'), # Save file as video_id.en.vtt
            'quiet': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

        if os.path.exists(output_path):
            with open(output_path, 'r', encoding='utf-8') as f:
                vtt_content = f.read()
            # Clean up the downloaded VTT file after reading
            os.remove(output_path)
            
            # Simple VTT cleaning
            lines = vtt_content.splitlines()
            transcript_parts = []
            for line in lines:
                # Skip metadata, timestamps, and empty lines
                if "WEBVTT" in line or "-->" in line or line.strip().isdigit() or not line.strip():
                    continue
                # Remove speaker tags like <v Speaker Name>
                cleaned_line = re.sub(r'<[^>]+>', '', line).strip()
                transcript_parts.append(cleaned_line)
            
            transcript_text = " ".join(transcript_parts)
            print(f"✅ Transcript fetched successfully using yt-dlp for video ID: {video_id}")
            return clean_transcript_text(transcript_text)
        else:
            print(f"❌ yt-dlp failed to download subtitles for video ID: {video_id}")
            return None
            
    except Exception as e:
        print(f"❌ An critical error occurred with yt-dlp: {e}")
        return None
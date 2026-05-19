from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi
from datetime import datetime, timedelta, timezone
from config import YOUTUBE_API_KEY, CHANNELS, HOURS_LOOKBACK

def get_youtube_client():
    return build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

def get_recent_videos(channel_id, channel_name):
    youtube = get_youtube_client()
    since = (datetime.now(timezone.utc) - timedelta(hours=HOURS_LOOKBACK)).isoformat()

    request = youtube.search().list(
        part="snippet",
        channelId=channel_id,
        publishedAfter=since,
        order="date",
        type="video",
        maxResults=5
    )
    response = request.execute()

    videos = []
    for item in response.get("items", []):
        videos.append({
            "id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "channel": channel_name,
            "published": item["snippet"]["publishedAt"],
            "url": f"https://youtube.com/watch?v={item['id']['videoId']}"
        })
    return videos

def get_transcript(video_id):
    try:
        ytt = YouTubeTranscriptApi()
        transcript = ytt.fetch(video_id)
        full_text = " ".join([t.text for t in transcript])
        # Limit to ~8000 words to control token cost
        words = full_text.split()
        if len(words) > 8000:
            full_text = " ".join(words[:8000]) + "..."
        return full_text
    except Exception as e:
        print(f"  No transcript: {e}")
        return None

def fetch_all_videos():
    all_videos = []
    for channel in CHANNELS:
        print(f"Checking {channel['name']}...")
        videos = get_recent_videos(channel["id"], channel["name"])
        for video in videos:
            transcript = get_transcript(video["id"])
            if transcript:
                video["transcript"] = transcript
                all_videos.append(video)
                print(f"  Got transcript: {video['title']}")
            else:
                print(f"  No transcript: {video['title']}")
    return all_videos
from googleapiclient.discovery import build

# --- REPLACE this with your own YouTube API key ---
API_KEY = 'AIzaSyAZPZLY-6yNW-izjz3hwgh2SuI46ngiO90'

def youtube_search(query, max_results=5):
    youtube = build("youtube", "v3", developerKey=API_KEY)
    request = youtube.search().list(
        part="snippet",
        maxResults=max_results,
        q=query,
        type="video"
    )
    response = request.execute()
    results = []
    for video in response['items']:
        title = video['snippet']['title']
        video_id = video['id']['videoId']
        channel = video['snippet']['channelTitle']
        description = video['snippet']['description']
        url = f"https://www.youtube.com/watch?v={video_id}"
        results.append({
            "title": title,
            "url": url,
            "channel": channel,
            "description": description
        })
    return results

if __name__ == "__main__":
    # Command-line inputs for user
    query = input("Enter your YouTube search topic (e.g. Bollywood interview): ")
    try:
        max_results = int(input("How many results do you want to see? (e.g. 5): "))
    except ValueError:
        print("Invalid number! Showing top 5 results.")
        max_results = 5

    results = youtube_search(query, max_results)

    # Print results and save to file
    print(f"\nTop {max_results} results for: '{query}'\n")
    with open("youtube_results.txt", "w", encoding='utf-8') as file:
        for idx, video in enumerate(results, start=1):
            output = (
                f"{idx}. Title: {video['title']}\n"
                f"   Channel: {video['channel']}\n"
                f"   URL: {video['url']}\n"
                f"   Description: {video['description'][:200]}...\n"
            )
            print(output)
            file.write(output + "\n")
    print("\nAll results saved to 'youtube_results.txt'.")


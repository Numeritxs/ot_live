import streamlink
import json

def main():
    try:
        print(get_stream())
    except Exception as e:
        print(f"An error occurred: {e}")

def get_stream():
    url = 'https://www.youtube.com/@operaciontriunfo/live'
    streams = streamlink.streams(url)

    if not streams:
        print("No streams found.")
        return

    stream = streams['best']
    return stream.url

if __name__ == "__main__":
    main()
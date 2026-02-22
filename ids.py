import subprocess

command = 'yt-dlp --simulate --extractor-args "youtube:skip=hls,dash,translated_subs;player-client=web_safari;player_skip=webpage,configs,initial_data,js" --lazy-playlist --download-archive ids.txt --force-write-archive --ignore-errors --ignore-no-formats-error --no-warnings -a batch.txt'

while True:
    subprocess.run(command, shell=True)
    print("\n Looped \n")

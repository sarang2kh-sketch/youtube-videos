rm -f p?.mp4; for k in 0 1 2 3; do python3 render.py part $k 4 2>err$k & done; wait
for k in 0 1 2 3; do echo "file p$k.mp4"; done > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -shortest -movflags +faststart film.mp4 && ffprobe -v error -show_entries format=duration,size -of csv=p=0 film.mp4

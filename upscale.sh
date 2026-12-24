# 4K with film grain through Topaz Video AI (Windows). usage: bash upscale.sh in.mp4 out.mp4 [grain 0-10] [size 0-5]
IN=$1; OUT=$2; G=$(python -c "print(${3:-5}/100)"); S=${4:-3}
T="C:/Program Files/Topaz Labs LLC/Topaz Video AI"
export TVAI_MODEL_DIR="C:/ProgramData/Topaz Labs LLC/Topaz Video AI/models"; export TVAI_MODEL_DATA_DIR="$TVAI_MODEL_DIR"
count() { ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1" | tr -d '\r,'; }
H=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 "$IN" | tr -d '\r' | awk -F, '{h=3840*$2/$1; if (h>2150 && h<2170) h=2160; print int(h/2+0.5)*2}')
WANT=$(count "$IN")
for try in 1 2 3; do
  "$T/ffmpeg.exe" -v error -y -i "$IN" -vf "tvai_up=model=rhea-1:scale=0:w=3840:h=$H:preblur=0:noise=0:details=0:halo=0:blur=0:compression=0:blend=0:device=0:vram=0.9:grain=$G:gsize=$S,scale=3840:$H:flags=lanczos" \
    -map 0:v -map 0:a? -c:a copy -c:v hevc_nvenc -preset p6 -rc vbr -cq 21 -b:v 0 -maxrate 90M -bufsize 180M -pix_fmt yuv420p -tag:v hvc1 -movflags +faststart "$OUT"
  GOT=$(count "$OUT"); [ "$GOT" = "$WANT" ] && { echo "OK $OUT 3840x$H $GOT frames $(du -m "$OUT" | cut -f1) MB"; exit 0; }
  echo "try $try: $GOT of $WANT frames"
done
exit 1

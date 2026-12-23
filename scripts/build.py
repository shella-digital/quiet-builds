import argparse, json, math, subprocess, tempfile
from pathlib import Path

def run(*args):
    subprocess.run(["ffmpeg","-v","error","-nostdin","-y",*args],check=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("plan",type=Path)
    p.add_argument("--out",type=Path,default=Path("output"))
    p.add_argument("--render",action="store_true")
    a=p.parse_args()
    d=json.loads(a.plan.read_text(encoding="utf-8-sig"))
    o=a.out
    o.mkdir(parents=True,exist_ok=True)
    shots=d["shots"]
    assert shots and all(math.isfinite(t) and 0<t<=30 for t,_,_ in shots)
    clock=0
    prompts=[]
    files=[]
    for i,(t,action,sound) in enumerate(shots,1):
        files.append(o/f"{i:02}.mp4")
        prompts.append(f"{i:02} [{clock:g}-{clock+t:g}s] Vertical realistic 9:16. {d['scene']}. Project: {d['object']} into {d['result']}. {action}. Preserve prior geometry and hand placement. No titles, speech or music. Foley: {sound}.")
        clock+=t
    (o/"prompts.txt").write_text("\n\n".join(prompts),encoding="utf8")
    (o/"caption.txt").write_text(f"From {d['object']} to {d['result']}. What would you reuse next?\nAI-generated concept. #Upcycling #GardenDesign #AIArt",encoding="utf8")
    print(len(shots), "shots,",clock,"seconds")
    if not a.render: return
    missing=[f.name for f in files if not f.is_file()]
    if missing: raise SystemExit("Missing: "+", ".join(missing))
    with tempfile.TemporaryDirectory(dir=o) as temp:
        root=Path(temp)
        entries=[]
        for i,(f,(t,_,_)) in enumerate(zip(files,shots)):
            part=root/f"part{i}.mp4"
            audio=subprocess.check_output(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=index","-of","csv=p=0",f]).strip()
            extra=[] if audio else ["-f","lavfi","-i","anullsrc=r=48000:cl=stereo"]
            run("-i",f,*extra,"-map","0:v:0","-map","0:a:0" if audio else "1:a:0",
                "-vf",f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={t}",
                "-af","apad","-t",str(t),"-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-ar","48000","-ac","2",part)
            entries.append("file "+part.name+"\nduration "+str(t))
        manifest=root/"list.txt"
        manifest.write_text("\n".join(entries),encoding="ascii")
        run("-f","concat","-i",manifest,"-c","copy","-movflags","+faststart",root/"final.mp4")
        (root/"final.mp4").replace(o/"final.mp4")

if __name__=="__main__":
    main()

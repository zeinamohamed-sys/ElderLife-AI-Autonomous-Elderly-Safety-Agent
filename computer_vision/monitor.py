import argparse, json, os, sys, urllib.request, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))
from pipeline import FallPipeline, iter_video_frames

def make_sink(a):
    def sink(ev):
        body = {"elderly_id": a.elderly_id, "kind": ev["kind"], "value": ev["value"]}
        print("EVENT ->", json.dumps({**body, "activity": ev["activity"]}), flush=True)
        if a.dry_run: return
        r = urllib.request.Request(a.api + "/events", json.dumps(body).encode(), {"Content-Type": "application/json", "X-Device-Key": a.device_key})
        try: urllib.request.urlopen(r, timeout=5).read()
        except Exception as ex: print("could not send event:", ex, file=sys.stderr)
    return sink

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--elderly-id", type=int, required=True); ap.add_argument("--source", default="0")
    ap.add_argument("--api", default="http://localhost:8000"); ap.add_argument("--device-key", default=os.getenv("DEVICE_KEY", "")); ap.add_argument("--min-conf", type=float, default=0.45)
    ap.add_argument("--every", type=float, default=0.1); ap.add_argument("--cooldown", type=float, default=10)
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--show", action="store_true"); a = ap.parse_args()
    if not a.dry_run and not a.device_key: sys.exit("--device-key is required")
    from app.pose_extractor import PoseExtractor
    sink = make_sink(a)
    pipe = FallPipeline(PoseExtractor(), sink, a.min_conf, a.every, fall_cooldown_s=a.cooldown)
    last_res, missed, pre_fall_frames, lying_streak, fall_sent = None, 0, 0, 0, False
    try:
        for frame, t in iter_video_frames(a.source):
            h, w = frame.shape[:2]
            if w > 960:
                frame = cv2.resize(frame, (960, int(h * (960.0 / w))))
            res = pipe.process(frame, t)
            if res is not None:
                act = res["activity"]
                if act in ("standing", "walking", "bending", "sitting"):
                    pre_fall_frames += 1
                    lying_streak = 0
                elif act in ("fall", "falling"):
                    fall_sent = True
                elif act == "lying":
                    lying_streak += 1
                    if (pre_fall_frames >= 1 or lying_streak >= 2) and not fall_sent:
                        sink({"kind": "fall", "value": res["confidence"], "activity": "fall"})
                        fall_sent = True
                    if fall_sent:
                        res = {**res, "activity": "fall"}
                last_res, missed = res, 0
            else:
                missed += 1
                if missed > 15: last_res = None
            if a.show:
                bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                label = f"{last_res['activity'].upper()} ({last_res['confidence']:.2f})" if last_res else "Detecting full body..."
                color = (0, 0, 255) if (last_res and last_res["activity"] in ("fall", "falling")) else (0, 255, 0)
                cv2.putText(bgr, label, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.85, color, 2)
                cv2.imshow("ElderLife (q quits)", bgr)
                if cv2.waitKey(1) & 0xFF == ord("q"): break
    finally:
        print(json.dumps(pipe.stats), file=sys.stderr)

if __name__ == "__main__": main()

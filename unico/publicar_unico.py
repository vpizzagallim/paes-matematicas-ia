"""Publica una sola vez el Reel de unico/post.json (con historia). Lo lanza post_unico.yml al subir cambios a unico/."""
import json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import publicar
d = json.load(open(os.path.join(RAIZ, "unico", "post.json"), encoding="utf-8"))
print(publicar.publicar_video(d["id"], None, os.path.join(RAIZ, "unico", d["video"]), d["texto"], 1500, historia=True))

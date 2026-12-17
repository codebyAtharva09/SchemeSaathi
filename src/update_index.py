"""Incremental update: re-embed only new or changed scheme sections; reuse every unchanged vector.

Nightly flow (see README "Keeping the data fresh"):
  1. fetch   download the latest scheme CSV to data/raw/Schemes.csv        (no model)
  2. clean   python prepare_dataset.py                                     (no model)
  3. update  python update_index.py   <- this file: compare + embed + publish
Compare: a section is identified by (scheme id, section) and fingerprinted by a SHA-1 of its text.
  new     = in the latest data, not in the stored index
  changed = same id and section, different fingerprint
  removed = in the stored index, not in the latest data (dropped)
Only new and changed sections are sent to Param 2 Embedding (no instruction: they are documents).
The previous index is kept as cache/index.prev.npy so a bad update can be rolled back.
"""
import hashlib
import json
import shutil
import sys

import numpy as np

import embed_client as E
import search as S

META = S.INDEX_FILE.with_name("index_meta.json")


def fingerprint(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def current_meta():
    return [{"scheme": c["scheme"], "kind": c["kind"], "sha1": fingerprint(c["text"])} for c in S.CHUNKS]


def write_meta():
    META.write_text(json.dumps(current_meta()), "utf-8")


def main(dry_run=False):
    if not META.exists():
        sys.exit("No index_meta.json: run build_index.py once first.")
    old_meta = json.loads(META.read_text("utf-8"))
    old_vecs = np.load(S.INDEX_FILE)
    old = {(m["scheme"], m["kind"]): (m["sha1"], i) for i, m in enumerate(old_meta)}
    new_meta = current_meta()
    todo, reuse = [], {}
    for j, m in enumerate(new_meta):
        hit = old.get((m["scheme"], m["kind"]))
        if hit and hit[0] == m["sha1"]:
            reuse[j] = hit[1]
        else:
            todo.append(j)
    new_ids = {m["scheme"] for m in new_meta}
    old_ids = {m["scheme"] for m in old_meta}
    changed = {new_meta[j]["scheme"] for j in todo} & old_ids
    print(f"schemes: {len(new_ids - old_ids)} new, {len(changed)} changed, {len(old_ids - new_ids)} removed; "
          f"sections to embed: {len(todo)} of {len(new_meta)} (reusing {len(reuse)})")
    if dry_run or not todo and len(new_meta) == len(old_meta):
        return
    vecs = np.zeros((len(new_meta), old_vecs.shape[1]), dtype=old_vecs.dtype)
    for j, i in reuse.items():
        vecs[j] = old_vecs[i]
    if todo:
        fresh = E.embed_docs([S.CHUNKS[j]["text"] for j in todo], dims=old_vecs.shape[1])
        vecs[todo] = fresh
    shutil.copy(S.INDEX_FILE, S.INDEX_FILE.with_name("index.prev.npy"))
    np.save(S.INDEX_FILE, vecs)
    write_meta()
    print("index updated; previous version saved as cache/index.prev.npy")


if __name__ == "__main__":
    main(dry_run="--dry-run" in sys.argv)

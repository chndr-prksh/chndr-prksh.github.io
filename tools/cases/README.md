# Case study pages

`work/<slug>/index.html` is generated from these scripts. Edit the content in `c*.py`, then run:

```
cd tools/cases && for f in c1_platform c2_claims c3_pdm c4_voice c5_trinkerr; do python3 $f.py; done
```

Bump `V` in `lib.py` when `case.css` or `case.js` changes, so browsers fetch the new files.

# The 3D exercises

The figures come from [talktofit-3d-exercises](https://github.com/cihataykas/talktofit-3d-exercises) (MIT). What is in this folder:

| File | What it is |
|---|---|
| `map.json` | For every exercise of the catalogue the clip that shows it, and why. `ship`: clips of the library. `made`: clips of our own. |
| `motions/` | The movements of our own clips, in the language of the library's `motions/`. |
| `extra.txt` | The exercises that the catalogue did not have: name, equipment and steps. |
| `extra.mjs` | Writes them into `frontend/src/lib/exercises-3d-data.js`. |
| `data-commit` | The commit of the branch `ex3d-data` that this version of the app shows. |
| `fetch-data.sh` | Downloads that commit into `media/ex3d`. `docker compose up` runs it. |

## Making or changing a clip

You need a checkout of the library at the `commit` that `map.json` names, with its Python set up as its README says, and ffmpeg.

1. Copy `motions/` over the library's `motions/`, apply `motions/fingers.patch` there once (`git apply motions/fingers.patch`) and run `python3 motions/fingers.py`: that gives the library a body whose fingers move, for the finger curls.
2. Change or add the movement in `motions/sets/u_*.py`, copy it over again, and run `python3 motions/build.py <clip>` in the library.
3. Run `python3 motions/check.py <clip>`. It names every limb that goes into the floor, the equipment or the body. Then look at it from all sides.
4. Put a new clip under `made` in `map.json`, with the ids it is for.
5. Back here, run `node scripts/build-ex3d.mjs <library>`, `node scripts/ex3d-pics.mjs <library>` and `node scripts/build-ex3d.mjs <library>` again.
6. Commit and push `media/ex3d` to the branch `ex3d-data`, put that commit into `data-commit`, and commit the rest as usual.

For a new exercise add a line to `extra.txt`, run `node scripts/ex3d/extra.mjs <library>` and `node scripts/build-coach-assets.mjs`, then go on from step 5.

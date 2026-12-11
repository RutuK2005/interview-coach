# Satellite image prep (satellite-tile-prep)

Repo: https://github.com/RutuK2005/satellite-tile-prep

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The 30-second, 2-minute and 5-minute explanations 

These are written to be spoken. They are honest about three things: the model was the team's work, the repo is a later rebuild rather than the code you ran at the hackathon, and the repo itself contains no model. Learn the 30-second version word for word; for the longer ones, learn the order of ideas and let your own words fill in.

## The 30-second version

> "At an ISRO hackathon my team built a super-resolution model, which takes a blurry low-resolution satellite image and predicts a sharper one. My part was the data preparation. Satellite images are huge 16-bit files, so I cut them into small overlapping tiles, normalised each spectral band, skipped tiles that were mostly empty or cloudy, and made matched low-res and high-res pairs for training. Afterwards I rebuilt that pipeline properly as an open-source Python tool called satellite-tile-prep. It has a command-line interface, runs scenes in parallel, stitches the model's output tiles back into one image without seams, and has 47 test functions."

## The 2-minute version

> "The project comes from an ISRO hackathon. My team trained a super-resolution model, and I owned the data pipeline that fed it.

The problem is that a satellite scene is not like a phone photo. A Sentinel-2 tile is about 11,000 by 11,000 pixels, it has several spectral bands like blue, green, red and near-infrared, and the values are 16-bit reflectance numbers, not 0 to 255. A neural network can't take that in one go, so the first step is tiling: I cut each scene into 256-pixel tiles that overlap by 32 pixels, and I mirror-pad the edges so the last row and column of tiles are complete.

Before tiling I normalise each band to roughly 0 to 1. I use the 2nd and 98th percentiles instead of the minimum and maximum, because one very bright cloud or glint pixel would otherwise squash all the real data into a tiny range. The normalisation numbers are saved to JSON, so the model sees exactly the same transform at training and at inference, and we can convert outputs back to real units.

Then each tile goes through simple quality rules: skip it if it's mostly nodata, like the black edge of the satellite's swath, mostly bright cloud, or completely flat. Every tile, kept or skipped, goes into a manifest CSV with the reason.

To make training data, I take each kept tile as the high-resolution target and create the low-resolution input by blurring it, shrinking it four times with bicubic interpolation, and optionally adding noise. For augmentation I apply the same random flip or rotation to both images, so the pair stays aligned.

After the model runs, a stitch step puts the output tiles back together, blending the overlaps with weights that fade towards each tile's edge, so you don't see seams.

At the hackathon this was a set of scripts. Later I rebuilt it as a proper package with a CLI, multiprocessing across scenes, and tests. One test tiles a scene and stitches it back with min-max normalisation and no skipping, and checks that the result equals the original exactly."

## The 5-minute version

Use this when the interviewer says "walk me through it" and gives you room. It follows the order of the pipeline. Pause after each paragraph; if they jump in with a question, that is a good sign.

> **Context.** "This started at an ISRO hackathon. Our team's idea was super-resolution: given a low-resolution satellite image, predict a higher-resolution one. That's useful because high-resolution imagery is expensive and covers small areas, while lower-resolution imagery is free and covers everything. My teammates worked on the model; I owned the data side, which turned out to be a big chunk of the work. Later I rewrote my part as a clean open-source tool, satellite-tile-prep, so I could show it properly. The repo is the preprocessing pipeline only; it doesn't include the model.

**The data.** Satellite images are multi-band rasters. For Sentinel-2 the useful 10-metre bands are blue, green, red and near-infrared, stored as 16-bit integers that are reflectance times 10,000. There are also nodata pixels, which are zeros outside the area the satellite imaged, and clouds. All of that has to be handled before anything reaches a model.

**Loading.** I load images with OpenCV using the 'unchanged' flag. The default flag would silently convert a 16-bit, four-band image into 8-bit colour and throw away most of the precision. Everything inside the tool is kept as height by width by bands, even single-band images, so no other code needs special cases.

**Normalisation.** Every method is the same formula, value minus an offset, divided by a scale, per band. For percentile normalisation the offset is the 2nd percentile and the scale is the distance to the 98th, and results are clipped to 0 to 1. Min-max and z-score are options too. I estimate the percentiles from a random sample of up to 500,000 valid pixels per scene, excluding nodata, which is much cheaper than sorting a hundred million values. The fitted numbers go into a small JSON file, which you can compute once over the whole dataset so every scene uses the same mapping.

**Tiling.** Tiles are 256 pixels with a 32-pixel overlap, so the window moves 224 pixels each step. The number of tiles per side is the ceiling of the remaining length over the stride, plus one. If the scene isn't an exact fit, I reflect-pad the bottom and right edges only, which means a tile's offset in the padded image is also its offset in the original. Tiles are NumPy views, so cutting them doesn't copy data.

**Filtering and the manifest.** For each tile I compute the fraction of nodata pixels from the raw values, the fraction of pixels that are bright in every band, which is my simple cloud rule, and the average per-band standard deviation. If nodata is above 20%, cloud above 30%, or the deviation is below 0.02, the tile is skipped. Every tile gets a row in manifest.csv with its scene, position, offsets, the stats file used, whether it was kept and why. That makes the dataset traceable and lets you re-filter later without re-tiling.

**Pairs.** For training pairs, the tile is the high-resolution target. The low-resolution input is the tile after a Gaussian blur, which stands in for the sensor's optical blur and also prevents aliasing, then a bicubic downscale by 2 or 4, then optional Gaussian noise. For augmentation I pick one of the eight flips and rotations of a square and apply it to both images. If you transformed them separately, the model would learn nonsense. A test checks that augmenting then degrading gives the same result as degrading then augmenting. Every tile uses its own seeded random generator, so runs are reproducible.

**Parallelism and robustness.** The tile step runs one scene per process with ProcessPoolExecutor. I used processes rather than threads because the per-tile loop is Python code, and Python's global interpreter lock would stop threads running it in parallel. Each scene is wrapped in a try/except, so one corrupt file is logged and skipped instead of killing a long batch.

**Stitching.** After the model has processed the tiles, the stitch step reads the offsets from the manifest and rebuilds the scene as a weighted average. With feather blending each tile's weight ramps down linearly towards its edges inside the overlap band, which hides seams where neighbouring model outputs disagree slightly. If the model's tiles are four times bigger, that's detected and the offsets are scaled. Optionally it converts back to the original 16-bit units.

**Testing.** There are 47 test functions, which run as 57 cases. The most important one tiles a scene, stitches it back with min-max scaling and no skip rules, and checks the 16-bit result is identical to the original, pixel for pixel. CI runs ruff and pytest on every push.

**What I'd do next.** Keep georeferencing using rasterio, which OpenCV drops; use the Sentinel-2 cloud mask instead of my brightness rule; read huge scenes in windows instead of loading them whole; and add a PyTorch Dataset that reads the pairs file directly."

## If they ask "what exactly did you do?"

> "At the hackathon, I wrote the preprocessing: tiling the imagery, normalising it, and producing the low-res and high-res pairs the model trained on. My teammates handled the model architecture and training. The open-source repo is my own later rebuild of that preprocessing, written with the help of AI coding assistants, and I've gone through, tested and can explain every part of it."

:::trap
"I built a super-resolution model for ISRO." The repo has no model, and the model was the team's. Say instead: "I built the data pipeline for our team's super-resolution model."

15. Cheat sheet

One line: the data pipeline for my team's ISRO-hackathon super-resolution model, rebuilt by me as an open-source, tested CLI. It tiles big 16-bit multispectral scenes, normalises per band, skips junk tiles, makes aligned LR/HR pairs, and stitches model outputs back without seams. No model in the repo.

Pipeline (4 commands)

stats: fit_stats, ≤500k valid px/scene, per-band p2/p98 → JSON (offset, scale)

tile: run_tiling → process_scene per process: load, normalise, grid, reflect-pad, cut views, filter, save .npy, manifest row

pairs: make_pairs: blur σ1 → bicubic ↓scale → noise → clip; same dihedral k on LR+HR

stitch: stitch_scene: manifest offsets × k, feather blend, crop, optional invert; holes = 0

Modules

io IMREAD_UNCHANGED, always (H, W, C)

normalize NormStats apply / invert / save / load

tiling make_grid, pad_to_grid, iter_tiles

filters evaluate_tile: nodata → cloud → low_variance

degrade degrade, dihedral, augment_pair

stitch blend_weights, stitch_tiles

pipeline workflows + pool + manifest; cli argparse

Key maths

norm = (raw − offset) / scale; raw = norm × scale + offset, rint, clip

stride = tile − overlap = 224; n = ceil((L − tile)/stride) + 1

1536 → 7 tiles/side, padded 1600; 10,980 → 49, padded 11,008

ramp = min(1, (d + 1)/(overlap + 1)); window = outer(ramp, ramp)

out = Σ wᵢ·tileᵢ / Σ wᵢ (divide only where covered)

overlap cost (256/224)² ≈ 1.31×

Defaults

tile 256, overlap 32, percentile 2–98, nodata 0

skip: nodata > 0.2, cloud (≥ 0.9 all bands) > 0.3, std scale 4 (2/3/4/8; tile must divide), blur 1.0, noise 0, augment 0, seed 0

workers min(4, CPUs), blend feather

Numbers (all reproduced)

47 test functions → 57 cases, all pass; ruff clean; CI 3.12 + 3.13

Demo: 3 × 49 = 147 tiles, 127 kept, 18 nodata, 2 cloud

254 pairs with --augment 1; HR 256², LR 64²

Red band stats: p2 354, p98 5039

Exact round trip: max diff 0 (test + full 1536² scene)

Exact round trip: the flags

tile --method minmax: no clipping

--no-filter: no holes

--nodata none: zeros count in min

stitch --denormalize: back to uint16

Why exact: same value under every weight; float error ~1e-7 ≪ 0.5 → rint

Test: test_pipeline.py::test_tile_then_stitch_restores_original

Why each choice

Percentile: clouds/glint can't squash contrast

Saved stats: same transform train + inference; invertible

Reflect pad: zeros look like nodata; bottom/right keeps offsets

Blur first: anti-alias + PSF stand-in

Same k for LR/HR: alignment; flips/rot90 commute with degrade

Processes: GIL; per-scene independence; small pickles

[seed, i]: per-tile reproducible randomness

Limitations (say them first)

No georeferencing (OpenCV) → rasterio next

Brightness cloud rule → SCL mask

Whole scene in RAM (~6 GB/worker full S2) → windowed reads

One scene = one core; failures don't change exit code

Synthetic blur ≠ real PSF; no Dataset/metrics in repo

--scale 3 fails with tile 256; nodata inside kept tiles → offset

Honesty lines: "My team built the model; I built the data pipeline." · "The repo is my later rebuild, not the hackathon scripts." · "Yes, I used AI coding assistants; I've reviewed, tested and can explain every part."

## Limitations and what I'd improve next 

Interviewers trust candidates who know the weak spots of their own work. Every item here is checked against the code. The first five are also in the README, so you are agreeing with your own documentation; the rest are things I found while checking.

## Limitations the README already states

1. **No georeferencing.** OpenCV reads pixels only, so outputs lose their coordinates and CRS. A stitched result cannot be dropped onto a map. *Fix:* read and write with rasterio when it is installed, and carry the transform per tile (a tile's transform is the scene's transform shifted by its `(y, x)` offset).
2. **Brightness-only cloud rule.** Misses thin cloud and cloud shadow, can flag bright roofs, sand or snow, and depends on the normalisation. Clouds also inflate the 98th percentile, so land comes out dark. *Fix:* use the Sentinel-2 SCL mask both when sampling statistics and when filtering tiles.
3. **Parallel only across scenes.** One huge scene runs on one core. *Fix:* split a big scene into strips or blocks of tile rows and process those in parallel.
4. **Synthetic degradation.** One fixed Gaussian blur, bicubic downscale and Gaussian noise per run; real sensors differ. *Fix:* randomise `blur_sigma` and `noise_std` per pair (and record them in `pairs.csv`), or estimate the real PSF; validate on real LR imagery.
5. **No training data loader.** *Fix:* a PyTorch `Dataset` that reads `pairs.csv` and returns `(lr, hr)` tensors, transposed to channels-first.

## Limitations I found while checking the code

6. **Whole scenes are loaded into memory, several times over.** The raw scene, its float32 normalised copy and padded copies of both exist at once inside `process_scene`. For a full 4-band Sentinel-2 tile that is roughly 6 GB per worker. *Fix:* windowed reading, and normalising per tile instead of per scene.
7. **The exact round trip depends on sampling.** Min and max are estimated from at most 500,000 sampled pixels per image. On bigger scenes a unique extreme pixel can be missed and then clipped; my 1000 × 1000 test with one bright pixel came back with a maximum difference of 5,001. *Fix:* compute exact min and max (cheap: one pass, no sorting) and sample only for percentiles.
8. **Nodata inside kept tiles is not restored.** A kept tile may be up to 20% nodata. Those zeros are normalised like dark ground (the model sees them), and after `--denormalize` they come back as each band's offset instead of 0. On the demo, 8,616 such pixels in `synthetic_01` came back as (252, 553, 354, 2177). Only areas with no tile at all are reset to 0. *Fix:* store a nodata mask per tile (or re-derive it from the source) and reapply it after stitching.
9. **`--scale 3` crashes with the default tile size.** The CLI and README offer 2, 3, 4 and 8, but 256 is not divisible by 3, and the error arrives as a traceback from inside `degrade`. *Fix:* validate `tile_size % scale == 0` once at the start of `make_pairs` and print a clear message.
10. **Failures are invisible to scripts.** Failed scenes are logged but not recorded in the manifest, and `tileprep` still exits with status 0. A hard worker crash (out of memory) breaks the whole pool. There is no retry or resume. *Fix:* a per-scene status table, a non-zero exit code on any failure, and skipping already-finished scenes on re-run.
11. **Storage is heavy.** One float32 `.npy` per tile (1 MiB each) is twice the raw size and creates many small files. *Fix:* float16 or uint16 tiles, sharded formats, or on-the-fly tiling from the manifest.
12. **Only `tile` is parallel.** `stats`, `pairs` and `stitch` run in one process. `pairs` would parallelise easily, because every tile already has its own seeded generator.
13. **Augmented copies can repeat.** With `--augment 2` or more, each copy draws k independently, so two copies of the same tile can be identical.
14. **More than 4 bands is half-supported.** Reading falls back to rasterio (untested), and writing through OpenCV failed for 5+ bands in my check, so stitched output would have to be `.npy`.
15. **Testing gaps.** CI runs only on Ubuntu; no real satellite data; the rasterio path, the scripts and z-score with filters are untested; no coverage measurement.
16. **Small portability detail.** The manifest's `source` column stores `str(path)`, so it has backslashes on Windows, while `tile_path` and `stats_path` always use forward slashes.

## What I would build next, in order

1. Validate `--scale` against the tile size up front and exit non-zero when any scene fails (small, high value).
2. Keep georeferencing with rasterio and write stitched GeoTIFFs.
3. Use the SCL band for cloud and shadow masking in both statistics and filtering, and reapply nodata masks after stitching.
4. Windowed reading so a full Sentinel-2 tile fits comfortably in memory, and block-level parallelism inside a scene.
5. Randomised degradations per pair, recorded in `pairs.csv`.
6. A PyTorch `Dataset` over `pairs.csv`, plus a small evaluation script computing PSNR and SSIM of bicubic versus a model.
7. CI on Windows as well as Linux, and a coverage report.

> When asked "what are the limitations?"
"Three big ones. It uses OpenCV, so it drops georeferencing; rasterio is the fix and it's the next thing I'd add. The cloud rule is just 'bright in every band', which misses shadows and thin cloud, so I'd use Sentinel-2's own cloud mask. And it loads whole scenes into memory, which is fine for a demo but would need windowed reading for full 11,000-pixel tiles. Smaller things: the synthetic blur is a simplification of real sensors, and a failed scene is logged but doesn't change the exit code."

## Traps: things not to say 

Each of these would be easy to say in the flow of an interview, and each can be checked against your public GitHub. Next to each is what to say instead.

:::trap "I built a super-resolution model for ISRO."
The repo has no model, and the model at the hackathon was your team's work.

**Say instead:** "I built the data pipeline for my team's super-resolution model at an ISRO hackathon, and later rebuilt it as an open-source tool."

:::trap "This is the code we used at the hackathon."
The README says the hackathon work was "a pile of one-off scripts" and this repo is those steps redone as one tool. The git history shows the code committed in November 2026.

**Say instead:** "At the hackathon it was a set of scripts; this repo is my clean rebuild of the same steps, with tests."

:::trap "Stitching always gives back the exact original image."
Only with `--method minmax --no-filter --nodata none` on the tile step and `--denormalize` on stitch, and on large scenes only if the sampled min and max are the true ones. The default percentile mode is lossy on purpose.

**Say instead:** "The tiling and stitching machinery is lossless: with min-max scaling and no skipping, a test reconstructs the original uint16 image exactly."

:::trap "It has 47 tests" (when someone has just run pytest and seen 57).
Both numbers are right, but say which is which.

**Say instead:** "47 test functions, which pytest runs as 57 cases because some are parametrised."

:::trap "It's 4× faster with multiprocessing" (or any speed-up number).
You never benchmarked at scale. On the demo, 3 workers were only slightly faster than 1.

**Say instead:** "It runs one scene per process, so it scales with cores across many scenes. I haven't benchmarked it at scale; on the small demo the gain is small because process start-up dominates."

:::trap "It processes full Sentinel-2 tiles easily."
It loads whole scenes and makes several float32 copies: roughly 6 GB per worker for a full 4-band tile. It was only run on synthetic 1,536-pixel scenes.

**Say instead:** "It's tested on synthetic scenes. For full 11,000-pixel tiles I'd use one or two workers, and the real fix is windowed reading."

:::trap "It detects clouds."
It flags pixels that are bright in every band. That's a heuristic, not cloud detection.

**Say instead:** "It skips tiles that are mostly bright in every band, a simple cloud heuristic. Real cloud masking would use Sentinel-2's SCL band."

:::trap "The outputs are GeoTIFFs" or "it keeps coordinates."
OpenCV drops georeferencing. Outputs are plain TIFFs or `.npy` files with no CRS.

**Say instead:** "It doesn't keep georeferencing yet; that's the first thing I'd add with rasterio."

:::trap "It supports any number of bands."
Reading more than 4 bands depends on the optional, untested rasterio path, and writing through OpenCV failed for 5+ bands when checked.

**Say instead:** "It's built and tested for up to 4 bands through OpenCV; more bands need rasterio, which is an optional, untested path."

:::trap "It supports 2×, 3×, 4× and 8×" (without the condition).
`--scale 3` with the default 256-pixel tiles raises an error, because 256 isn't divisible by 3.

**Say instead:** "The pairs step accepts 2, 3, 4 or 8, as long as the tile size divides by the scale, so 3× needs tiles like 192 or 240."

:::trap "I trained it on real ISRO / Sentinel-2 data and got X dB PSNR."
The repo has no metrics and no real data. Any figure from the hackathon must be one you actually remember and can explain.

**Say instead:** "The repo prepares data; it doesn't evaluate a model. For evaluation I'd compare against bicubic with PSNR and SSIM on held-out scenes."

:::trap "I didn't use any AI tools" (or being evasive about it).
The code was written with heavy AI help, and dishonesty here is a bigger risk than the fact itself.

**Say instead:** "Yes, I used AI coding assistants. I reviewed every module, ran the tests and the demo, verified the README numbers, and I can explain every design decision and limitation."

:::trap "I wrote it in a couple of evenings" or "it took months."
Both invite awkward follow-ups. The history shows the code going in on one day, 11 November 2026, with README revisions later.

**Say instead:** "The rebuild came together quickly because I knew the steps from the hackathon and used AI assistance; most of my time since has gone into verifying and understanding it."

:::trap "Overlap doesn't cost anything."
At 256/32 you process about 31% more tiles than without overlap.

**Say instead:** "Overlap costs about 30% more tiles at these settings, and it buys seam-free stitching."

:::trap "Percentile normalisation is lossless" or "min-max is always better."
Percentile clipping deliberately discards the tails; min-max is lossless but lets outliers ruin contrast.

**Say instead:** "Percentile is the default because it's robust to clouds and glint; min-max is there when you need an exact inverse."

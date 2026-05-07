# image defect detector

analyses images for common defects: blur, noise, brightness, contrast.  
returns a score from 0 to 100 and a list of problems.

## why

useful for print pipelines — quickly filter out bad images before sending to print.  
no ML, just opencv + numpy, so it's fast and has minimal dependencies.

## install

```
pip install opencv-python numpy
```

## usage

single image:
```
python3 main.py photo.jpg
```

entire folder:
```
python3 main.py images/
```

## example output

```
---------------------------------------------
file:       bad_blurry.jpg
blur:       2.7
noise:      35.7
brightness: 29.3
contrast:   168.0
score:      50/100  -> OK
problems:   blurry, too dark
---------------------------------------------
total: 6 images | avg score: 63.3 | bad: 0
```

## how the score works

starts at 100, points are deducted:

- blur < 100 → -30
- noise > 50 → -20
- brightness < 50 or > 200 → -20
- contrast < 50 → -20

## structure

```
main.py       - entry point, batch processing
detector.py   - all analysis logic
utils.py      - file loading, output
images/       - test images
```

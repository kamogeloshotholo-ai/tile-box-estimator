# Tile Box Estimator

A small Python command-line tool that turns rectangular room and tile dimensions into an estimated number of tiles and boxes. A practical portfolio sample built for review, separate from any course submission.

## Try it

Python 3.9+; no third-party packages, accounts or network access.

```sh
python tile_estimate.py 4 3 0.6 0.6 --waste 10 --tiles-per-box 6
```

For this fictional 4 m × 3 m room, the result is 12.00 m², 37 tiles and 7 boxes.

```sh
python -m unittest -v
```

This is an area-based estimate, not a cutting plan or final order. It does not model grout spacing, staggered layouts, offcut reuse, obstacles or individual room geometry. Confirm measurements and box contents before purchasing.

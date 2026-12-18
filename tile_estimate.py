"""Estimate boxes of tiles from dimensions in metres, using Python's standard library."""
import argparse
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from math import ceil


def number(value, label, minimum, maximum):
    try:
        parsed = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f'{label} must be a number') from exc
    if not parsed.is_finite() or not minimum <= parsed <= maximum:
        raise ValueError(f'{label} must be between {minimum} and {maximum}')
    return parsed


def estimate(room_length, room_width, tile_length, tile_width, waste, tiles_per_box):
    length, width, tile_l, tile_w = [
        number(value, label, Decimal('0.001'), Decimal('1000'))
        for label, value in zip(
            ('room length', 'room width', 'tile length', 'tile width'),
            (room_length, room_width, tile_length, tile_width),
        )
    ]
    allowance = number(waste, 'waste percentage', Decimal(0), Decimal(100))
    if type(tiles_per_box) is not int or tiles_per_box < 1:
        raise ValueError('tiles per box must be a positive whole number')
    area = length * width
    adjusted_tiles = Fraction(length) * Fraction(width) * (1 + Fraction(allowance) / 100)
    adjusted_tiles /= Fraction(tile_l) * Fraction(tile_w)
    tiles = ceil(adjusted_tiles)
    return area, tiles, (tiles + tiles_per_box - 1) // tiles_per_box


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('room_length', 'room_width', 'tile_length', 'tile_width'):
        parser.add_argument(name)
    parser.add_argument('--waste', default='10', help='percentage, default 10')
    parser.add_argument('--tiles-per-box', required=True, type=int)
    try:
        area, tiles, boxes = estimate(**vars(parser.parse_args()))
    except ValueError as exc:
        parser.error(str(exc))
    print(f'Floor area: {area:.2f} m²')
    print(f'Estimated tiles: {tiles}')
    print(f'Boxes to buy: {boxes}')


if __name__ == '__main__':
    main()

use pyo3::prelude::*;
use std::collections::{HashMap, HashSet};

#[derive(Debug, Clone)]
struct Tile {
    loc: (usize, usize),
    pipe: char,
    connections: HashSet<(usize, usize)>,
}

type InputType = HashMap<(usize, usize), Tile>;

fn create_tile(ch: char, loc: (usize, usize)) -> Tile {
    let mut connections: HashSet<(usize, usize)> = HashSet::new();
    let (row, col) = loc;

    match ch {
        '|' => {
            connections.insert((row - 1, col));
            connections.insert((row + 1, col));
        }
        '-' => {
            connections.insert((row, col - 1));
            connections.insert((row, col + 1));
        }
        'L' => {
            connections.insert((row - 1, col));
            connections.insert((row, col + 1));
        }
        'J' => {
            connections.insert((row - 1, col));
            connections.insert((row, col - 1));
        }
        '7' => {
            connections.insert((row + 1, col));
            connections.insert((row, col - 1));
        }
        'F' => {
            connections.insert((row + 1, col));
            connections.insert((row, col + 1));
        }
        _ => (),
    }

    Tile {
        loc,
        pipe: ch,
        connections,
    }
}

fn read_file(inp: &str) -> InputType {
    let mut tiles: HashMap<(usize, usize), Tile> = HashMap::new();

    for (row, line) in inp.lines().enumerate() {
        for (col, ch) in line.chars().enumerate() {
            let loc = (row + 1, col + 1);
            tiles.insert(loc, create_tile(ch, loc));
        }
    }
    tiles
}

fn find_journey(tiles: &InputType) -> Vec<&Tile> {
    // find starting point
    let mut journey: Vec<&Tile> = Vec::new();
    for (_, tile) in tiles {
        if tile.pipe == 'S' {
            journey.push(tile);
            break;
        }
    }

    // find first connection
    for (_, tile) in tiles {
        if tile.connections.contains(&journey[0].loc) {
            journey.push(tile);
            break;
        }
    }

    // move through pipes
    let mut curr_tile: &Tile;
    let mut curr_pipe = ' ';

    while curr_pipe != 'S' {
        let last_tile = journey.last().unwrap();
        let last_to_last_tile = journey.get(journey.len() - 2).unwrap();

        for connection in last_tile.connections.iter() {
            if connection != &last_to_last_tile.loc {
                curr_tile = tiles.get(connection).unwrap();
                curr_pipe = curr_tile.pipe;
                journey.push(curr_tile);
                break;
            }
        }
    }

    journey
}

fn get_direction(last_tile: &Tile, curr_tile: &Tile) -> (i32, i32) {
    (
        curr_tile.loc.0 as i32 - last_tile.loc.0 as i32,
        curr_tile.loc.1 as i32 - last_tile.loc.1 as i32,
    )
}

fn get_all_locs_at_left_n_right(
    tiles: &InputType,
    curr_tile: &Tile,
    direction: (i32, i32),
    journey_locs: &HashSet<(usize, usize)>,
) -> (HashSet<(usize, usize)>, HashSet<(usize, usize)>) {
    let curr_original = curr_tile.clone();
    let mut tiles_left: HashSet<(usize, usize)> = HashSet::new();
    let mut tiles_right: HashSet<(usize, usize)> = HashSet::new();

    let left: (i32, i32) = match direction {
        (0, 1) => (-1, 0),
        (0, -1) => (1, 0),
        (1, 0) => (0, 1),
        (-1, 0) => (0, -1),
        _ => (0, 0),
    };

    let mut curr_tile = &curr_original;
    loop {
        let next_tile = tiles.get(&(
            (curr_tile.loc.0 as i32 + left.0) as usize,
            (curr_tile.loc.1 as i32 + left.1) as usize,
        ));
        match next_tile {
            Some(next_tile) => {
                if !journey_locs.contains(&next_tile.loc) {
                    tiles_left.insert(next_tile.loc);
                    curr_tile = next_tile;
                } else {
                    break;
                }
            }
            None => break,
        }
    }

    let right = (-left.0, -left.1);
    let mut curr_tile = &curr_original;
    loop {
        let next_tile = tiles.get(&(
            (curr_tile.loc.0 as i32 + right.0) as usize,
            (curr_tile.loc.1 as i32 + right.1) as usize,
        ));
        match next_tile {
            Some(next_tile) => {
                if !journey_locs.contains(&next_tile.loc) {
                    tiles_right.insert(next_tile.loc);
                    curr_tile = next_tile;
                } else {
                    break;
                }
            }
            None => break,
        }
    }

    (tiles_left, tiles_right)
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let tiles = read_file(inp);
    let journey = find_journey(&tiles);
    ((journey.len() - 2) as f32 / 2.0).ceil() as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let tiles = read_file(inp);
    let journey = find_journey(&tiles);

    let mut tiles_on_left: HashSet<(usize, usize)> = HashSet::new();
    let mut tiles_on_right: HashSet<(usize, usize)> = HashSet::new();

    let journey_locs: HashSet<(usize, usize)> = journey.iter().map(|tile| tile.loc).collect();

    let mut last_direction = get_direction(journey[1], journey[0]);
    for path in journey.windows(2) {
        let last_tile = path.get(0).unwrap();
        let curr_tile = path.get(1).unwrap();
        let direction = get_direction(last_tile, curr_tile);

        let (tiles_left_curr, tiles_right_curr) =
            get_all_locs_at_left_n_right(&tiles, curr_tile, direction, &journey_locs);
        tiles_on_left = tiles_on_left.union(&tiles_left_curr).cloned().collect();
        tiles_on_right = tiles_on_right.union(&tiles_right_curr).cloned().collect();

        if last_direction != direction {
            let (tiles_left_last, tiles_right_last) =
                get_all_locs_at_left_n_right(&tiles, last_tile, direction, &journey_locs);
            tiles_on_left = tiles_on_left.union(&tiles_left_last).cloned().collect();
            tiles_on_right = tiles_on_right.union(&tiles_right_last).cloned().collect();
        }

        last_direction = direction;
    }

    let max_row = tiles.keys().map(|(row, _)| row).max().unwrap();
    let max_col = tiles.keys().map(|(_, col)| col).max().unwrap();

    let mut left_is_good = true;
    for (row, col) in tiles_on_left.iter() {
        if row == max_row || col == max_col {
            left_is_good = false;
            break;
        }
    }

    if left_is_good {
        tiles_on_left.len() as i64
    } else {
        tiles_on_right.len() as i64
    }
}

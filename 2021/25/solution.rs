use pyo3::prelude::*;
use std::collections::HashMap;

#[derive(Debug, Eq, PartialEq, Hash, Clone)]
enum Direction {
    East,
    South,
}

#[derive(Debug, Eq, PartialEq, Hash, Clone)]
enum CellValue {
    Cucumber(Direction),
    Empty,
}

#[derive(Eq, PartialEq, Hash, Clone, Copy, Debug)]
struct CellLocation {
    x: usize,
    y: usize,
}

impl CellLocation {
    fn new(x: usize, y: usize) -> Self {
        Self { x, y }
    }
}

struct Grid {
    cells: HashMap<CellLocation, CellValue>,
    shape: (i32, i32),
}

impl Grid {
    fn new() -> Self {
        Self {
            cells: HashMap::new(),
            shape: (0, 0),
        }
    }

    fn get(&self, location: CellLocation) -> Option<&CellValue> {
        self.cells.get(&location)
    }

    fn clone(&self) -> Self {
        Self {
            cells: self.cells.clone(),
            shape: self.shape,
        }
    }

    fn move_cucumber(&mut self, loc: CellLocation) {
        let cucumber = self.get(loc).unwrap().clone();
        self.cells.insert(loc, CellValue::Empty);

        if let CellValue::Cucumber(Direction::East) = cucumber {
            self.cells.insert(
                self.loc_at_east_of(loc),
                CellValue::Cucumber(Direction::East),
            );
        } else if let CellValue::Cucumber(Direction::South) = cucumber {
            self.cells.insert(
                self.loc_at_south_of(loc),
                CellValue::Cucumber(Direction::South),
            );
        }
    }

    fn loc_at_east_of(&self, loc: CellLocation) -> CellLocation {
        CellLocation::new((loc.x + 1) % self.shape.0 as usize, loc.y)
    }

    fn loc_at_south_of(&self, loc: CellLocation) -> CellLocation {
        CellLocation::new(loc.x, (loc.y + 1) % self.shape.1 as usize)
    }

    fn loc_at_north_of(&self, loc: CellLocation) -> CellLocation {
        let mut new_y = loc.y as i32 - 1 % self.shape.1;
        if new_y < 0 {
            new_y += self.shape.1;
        }
        CellLocation::new(loc.x, new_y as usize)
    }

    fn loc_at_west_of(&self, loc: CellLocation) -> CellLocation {
        let mut new_x = loc.x as i32 - 1 % self.shape.0;
        if new_x < 0 {
            new_x += self.shape.0;
        }
        CellLocation::new(new_x as usize, loc.y)
    }

    fn value_at_west_of(&self, loc: CellLocation) -> &CellValue {
        self.get(self.loc_at_west_of(loc)).unwrap()
    }

    fn value_at_north_of(&self, loc: CellLocation) -> &CellValue {
        self.get(self.loc_at_north_of(loc)).unwrap()
    }
}

fn read_file(inp: &str) -> Grid {
    let mut grid: Grid = Grid::new();
    for (i, line) in inp.lines().enumerate() {
        for (j, char) in line.chars().enumerate() {
            let location = CellLocation::new(j, i);
            let value = match char {
                '>' => CellValue::Cucumber(Direction::East),
                'v' => CellValue::Cucumber(Direction::South),
                _ => CellValue::Empty,
            };
            grid.cells.insert(location, value);
        }
    }
    grid.shape = (
        grid.cells.keys().map(|k| k.x).max().unwrap() as i32 + 1,
        grid.cells.keys().map(|k| k.y).max().unwrap() as i32 + 1,
    );
    grid
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let grid = read_file(inp);
    let mut step = 0;
    let mut grid = grid.clone();
    let mut next_grid = grid.clone();

    let mut no_east_movement = false;
    let mut no_south_movement = false;

    while !(no_east_movement && no_south_movement) {
        no_east_movement = true;
        for (loc, val) in &grid.cells {
            if let CellValue::Empty = val {
                if let CellValue::Cucumber(Direction::East) = grid.value_at_west_of(*loc) {
                    next_grid.move_cucumber(next_grid.loc_at_west_of(*loc));
                    no_east_movement = false;
                }
            }
        }

        grid = next_grid;
        next_grid = grid.clone();

        no_south_movement = true;
        for (loc, val) in &grid.cells {
            if let CellValue::Empty = val {
                if let CellValue::Cucumber(Direction::South) = grid.value_at_north_of(*loc) {
                    next_grid.move_cucumber(next_grid.loc_at_north_of(*loc));
                    no_south_movement = false;
                }
            }
        }

        grid = next_grid;
        next_grid = grid.clone();

        step += 1;
    }

    step as i64
}

#[pyfunction]
pub fn part2(_inp: &str) -> i64 {
    // day 25 has only one part
    0
}

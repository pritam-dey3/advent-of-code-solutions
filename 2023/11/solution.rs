use itertools::Itertools;
use pyo3::prelude::*;

type InputType = Vec<Vec<char>>;

fn read_file(inp: &str) -> InputType {
    inp.lines().map(|line| line.chars().collect()).collect()
}

fn get_expanded_image(image: &InputType) -> InputType {
    let mut res = image.clone();

    // expand rows
    let mut expand_idxs: Vec<usize> = Vec::new();
    for (i, row) in image.iter().enumerate() {
        if row.iter().all(|c| *c == '.') {
            expand_idxs.push(i);
        }
    }
    for i in expand_idxs.iter().rev() {
        res.insert(*i, vec!['.'; image[0].len()]);
    }

    // expand cols
    let mut expand_idxs: Vec<usize> = Vec::new();
    for i in 0..image[0].len() {
        if image.iter().all(|row| row[i] == '.') {
            expand_idxs.push(i);
        }
    }
    for row in res.iter_mut() {
        for i in expand_idxs.iter().rev() {
            row.insert(*i, '.');
        }
    }
    res
}

fn get_galaxy_coordinates(image: &InputType) -> Vec<(usize, usize)> {
    let mut res = Vec::new();
    for (i, row) in image.iter().enumerate() {
        for (j, c) in row.iter().enumerate() {
            if *c == '#' {
                res.push((i, j));
            }
        }
    }
    res
}

fn get_expand_adjusted_coordinates(image: &InputType, scale: usize) -> Vec<(usize, usize)> {
    let coords = get_galaxy_coordinates(image);

    let mut expand_row_idxs: Vec<usize> = Vec::new();
    for (i, row) in image.iter().enumerate() {
        if row.iter().all(|c| *c == '.') {
            expand_row_idxs.push(i);
        }
    }

    let mut expand_col_idxs: Vec<usize> = Vec::new();
    for i in 0..image[0].len() {
        if image.iter().all(|row| row[i] == '.') {
            expand_col_idxs.push(i);
        }
    }

    let mut expand_row_adjusted_coords = Vec::new();
    for (i, j) in coords.iter() {
        let expand = expand_row_idxs.iter().filter(|idx| **idx < *i).count();
        expand_row_adjusted_coords.push((*i + (scale - 1) * expand, *j));
    }

    let mut expand_col_adjusted_coords = Vec::new();
    for (i, j) in expand_row_adjusted_coords.iter() {
        let expand = expand_col_idxs.iter().filter(|idx| **idx < *j).count();
        expand_col_adjusted_coords.push((*i, *j + (scale - 1) * expand));
    }

    expand_col_adjusted_coords
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let image = get_expanded_image(&read_file(inp));
    let coordinates = get_galaxy_coordinates(&image);

    let mut res = 0;
    for pair in coordinates.iter().combinations(2) {
        let (x1, y1) = pair[0];
        let (x2, y2) = pair[1];
        let dist = (*x1 as i32 - *x2 as i32).abs() + (*y1 as i32 - *y2 as i32).abs();
        res += dist;
    }

    res as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let coordinates = get_expand_adjusted_coordinates(&read_file(inp), 1000000);

    let mut res: i64 = 0;
    for pair in coordinates.iter().combinations(2) {
        let (x1, y1) = pair[0];
        let (x2, y2) = pair[1];
        let dist = (*x1 as i64 - *x2 as i64).abs() + (*y1 as i64 - *y2 as i64).abs();
        res += dist;
    }

    res
}

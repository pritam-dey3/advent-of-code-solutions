use pyo3::prelude::*;
use regex::Regex;
use std::collections::HashMap;
use std::collections::HashSet;

fn get_part_numbers(engine: &[Vec<String>]) -> (Vec<Vec<i32>>, HashMap<i32, i32>) {
    let mut eng_numbers = vec![vec![0; engine.first().unwrap().len()]; engine.len()];
    let mut part_numbers = vec![vec![0; engine.first().unwrap().len()]; engine.len()];
    let symbol = Regex::new(r"[^0-9.]").unwrap();
    let num = Regex::new(r"\d+").unwrap();
    let mut numbers_map = HashMap::<i32, i32>::new();

    let mut numbers_id = 1;
    for (i, row) in engine.iter().enumerate() {
        let row_str: String = row.concat();

        for capture in num.captures_iter(&row_str) {
            let capture = capture.get(0).unwrap();
            let val_start = capture.start();
            let val_end = capture.end();

            for idx in val_start..val_end {
                eng_numbers[i][idx] = numbers_id;
            }
            numbers_map.insert(numbers_id, capture.as_str().parse().unwrap());
            numbers_id += 1;
        }
    }

    for (i, row) in engine.iter().enumerate() {
        for (j, val) in row.iter().enumerate() {
            if symbol.is_match(val) {
                part_numbers[i - 1][j - 1] = eng_numbers[i - 1][j - 1];
                part_numbers[i - 1][j] = eng_numbers[i - 1][j];
                part_numbers[i - 1][j + 1] = eng_numbers[i - 1][j + 1];
                part_numbers[i][j - 1] = eng_numbers[i][j - 1];
                part_numbers[i][j + 1] = eng_numbers[i][j + 1];
                part_numbers[i + 1][j - 1] = eng_numbers[i + 1][j - 1];
                part_numbers[i + 1][j] = eng_numbers[i + 1][j];
                part_numbers[i + 1][j + 1] = eng_numbers[i + 1][j + 1];
            }
        }
    }

    (part_numbers, numbers_map)
}

fn parse_engine(inp: &str) -> Vec<Vec<String>> {
    inp.lines()
        .map(|line| line.chars().map(|c| c.to_string()).collect())
        .collect()
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let engine = parse_engine(inp);
    let (part_numbers, numbers_map) = get_part_numbers(&engine);

    let unique_numbers: HashSet<_> = part_numbers.iter().flat_map(|row| row.iter()).collect();

    let mut sum = 0;
    for num in unique_numbers {
        if num == &0 {
            continue;
        }
        sum += numbers_map.get(num).unwrap();
    }

    sum as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let engine = parse_engine(inp);
    let (part_numbers, numbers_map) = get_part_numbers(&engine);

    let gear_pat = Regex::new(r"\*").unwrap();

    let mut sum = 0;
    for (i, row) in engine.iter().enumerate() {
        for (j, val) in row.iter().enumerate() {
            if gear_pat.is_match(val) {
                let gear_ids = vec![
                    part_numbers[i - 1][j - 1],
                    part_numbers[i - 1][j],
                    part_numbers[i - 1][j + 1],
                    part_numbers[i][j - 1],
                    part_numbers[i][j + 1],
                    part_numbers[i + 1][j - 1],
                    part_numbers[i + 1][j],
                    part_numbers[i + 1][j + 1],
                ];

                let unq_gear_numbers: HashSet<_> = gear_ids.iter().collect();
                if unq_gear_numbers.len() == 3 {
                    let mut mult = 1;
                    for num in unq_gear_numbers {
                        if num == &0 {
                            continue;
                        }
                        mult *= numbers_map.get(num).unwrap();
                    }
                    sum += mult;
                }
            }
        }
    }

    sum as i64
}

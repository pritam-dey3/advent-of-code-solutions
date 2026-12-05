use pyo3::prelude::*;
use std::collections::HashMap;
use std::fs;

fn sort_ids(inp: &str) -> Vec<i32> {
    let mut counts = HashMap::<&str, u16>::new();

    for line in inp.lines() {
        match counts.get_mut(line) {
            Some(v) => {
                *v += 1;
            }
            None => {
                counts.insert(line, 1);
            }
        }
    }

    let mut all_ids: Vec<&str> = counts.keys().copied().collect();
    all_ids.sort_by_key(|&k| counts.get(k).ok_or(0u16));

    let all_ids = all_ids.iter().map(|&v| v.parse().unwrap()).collect();
    return all_ids;
}

#[pyfunction]
pub fn part1(inp: &str) -> i32 {
    let sorted_ids = sort_ids(inp);
    return sorted_ids[sorted_ids.len() - 1]
        * sorted_ids[sorted_ids.len() - 2]
        * sorted_ids[sorted_ids.len() - 3];
}

#[pyfunction]
pub fn part2(inp: &str) -> i32 {
    let sorted_ids = sort_ids(inp);
    return sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
}

// fn main() -> Result<(), Box<dyn std::error::Error>> {
//     let inp = fs::read_to_string("2026/1/input.txt")?;

//     let answer = part1(&inp);
//     println!("Answer p1: {answer}");

//     let answer = part2(&inp);
//     println!("Answer p2 {answer}");

//     return Ok(());
// }

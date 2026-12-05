use std::collections::HashMap;

use pyo3::prelude::*;

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let waypoints = vec!['r', 'o', 'y', 'g', 'b', 'v'];
    let mut wp = waypoints.iter().cycle();
    let mut distance: i64 = 0;

    let mut next_wp = wp.next().unwrap();
    for p in inp.chars(){
        if p == *next_wp {
            distance += 6;
            continue;
        }
        while p != *next_wp {
            distance += 1;
            next_wp = wp.next().unwrap();
        }
    }

    return distance;
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let mut counts = HashMap::<char, u16>::new();

    for p in inp.chars() {
        match counts.get_mut(&p) {
            Some(v) => {
                *v += 1;
            }
            None => {
                counts.insert(p, 1);
            }
        }
    }

    let mut new_program = String::new();

    for p in "rvbgyo".chars() {
        match counts.get_mut(&p) {
            Some(v) => {
                new_program.push_str(&p.to_string().repeat((*v).into()));
            }
            None => continue
        }
    }

    return part1(&new_program);
}

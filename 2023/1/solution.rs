use pyo3::prelude::*;
use regex::Regex;

const NUMBER_WORDS: [(&str, &str); 9] = [
    ("one", "1"),
    ("two", "2"),
    ("three", "3"),
    ("four", "4"),
    ("five", "5"),
    ("six", "6"),
    ("seven", "7"),
    ("eight", "8"),
    ("nine", "9"),
];

fn calibration_value(line: &str) -> i64 {
    let re_pat = Regex::new(r"\d").unwrap();
    let numbers: Vec<&str> = re_pat.find_iter(line).map(|m| m.as_str()).collect();
    format!("{}{}", numbers[0], numbers[numbers.len() - 1])
        .parse()
        .unwrap()
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    inp.lines().map(calibration_value).sum()
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let mut sum = 0;
    for line_inp in inp.lines() {
        let mut line = line_inp.to_string();
        for (key, value) in NUMBER_WORDS {
            line = line.replace(key, &format!("{key}{value}{key}"));
        }
        sum += calibration_value(&line);
    }
    sum
}

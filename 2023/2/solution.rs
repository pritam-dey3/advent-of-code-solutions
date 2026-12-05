use pyo3::prelude::*;
use regex::Regex;

fn get_game_red_green_blue(line: &str) -> (i32, Vec<i32>, Vec<i32>, Vec<i32>) {
    let re_game = Regex::new(r"Game (\d+):").unwrap();
    let re_red = Regex::new(r"(\d+) red").unwrap();
    let re_green = Regex::new(r"(\d+) green").unwrap();
    let re_blue = Regex::new(r"(\d+) blue").unwrap();

    let game: i32 = re_game
        .captures(line)
        .unwrap()
        .get(1)
        .unwrap()
        .as_str()
        .parse()
        .unwrap();

    let reds: Vec<i32> = re_red
        .captures_iter(line)
        .map(|capture| capture.get(1).unwrap().as_str().parse::<i32>().unwrap())
        .collect();

    let greens: Vec<i32> = re_green
        .captures_iter(line)
        .map(|capture| capture.get(1).unwrap().as_str().parse::<i32>().unwrap())
        .collect();

    let blues: Vec<i32> = re_blue
        .captures_iter(line)
        .map(|capture| capture.get(1).unwrap().as_str().parse::<i32>().unwrap())
        .collect();

    (game, reds, greens, blues)
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let red_limit = 12;
    let green_limit = 13;
    let blue_limit = 14;

    let mut sum = 0;
    for line in inp.lines() {
        let (game, reds, greens, blues) = get_game_red_green_blue(line);
        let limits_crossed = reds.iter().any(|red| *red > red_limit)
            || greens.iter().any(|green| *green > green_limit)
            || blues.iter().any(|blue| *blue > blue_limit);
        if !limits_crossed {
            sum += game;
        }
    }

    sum as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let mut sum = 0;
    for line in inp.lines() {
        let (_, reds, greens, blues) = get_game_red_green_blue(line);

        let min_red = reds.iter().max().unwrap();
        let min_green = greens.iter().max().unwrap();
        let min_blue = blues.iter().max().unwrap();

        sum += min_red * min_green * min_blue;
    }

    sum as i64
}

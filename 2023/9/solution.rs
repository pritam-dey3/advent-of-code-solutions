use pyo3::prelude::*;

type InputType = Vec<Vec<i32>>;

fn read_file(inp: &str) -> InputType {
    inp.lines()
        .map(|line| line.split(' ').map(|x| x.parse().unwrap()).collect())
        .collect()
}

fn extrapolate(hist: &[i32]) -> i32 {
    if hist.iter().all(|&x| x == 0) {
        return 0;
    }
    let diff: Vec<i32> = hist.windows(2).map(|x| x[1] - x[0]).collect();
    diff[diff.len() - 1] + extrapolate(&diff)
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let histories = read_file(inp);
    let mut res = 0;
    for hist in &histories {
        res += extrapolate(hist) + hist[hist.len() - 1];
    }
    res as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let histories = read_file(inp);
    let mut res = 0;
    for hist in &histories {
        let rev_hist: Vec<i32> = hist.iter().rev().copied().collect();
        res += extrapolate(&rev_hist) + rev_hist[rev_hist.len() - 1];
    }
    res as i64
}

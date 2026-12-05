use pyo3::prelude::*;

type InputType = Vec<(String, Vec<usize>, Vec<usize>)>;

fn read_file(inp: &str) -> InputType {
    let mut inputs: InputType = Vec::new();

    for line in inp.lines() {
        let (spring_str, count_str) = line.split_at(line.find(' ').unwrap());
        let spring = spring_str.to_string();
        let counts: Vec<usize> = count_str
            .trim()
            .split(',')
            .map(|x| x.parse().unwrap())
            .collect();
        let missing_idxs: Vec<usize> = spring_str.match_indices('?').map(|(idx, _)| idx).collect();
        inputs.push((spring, missing_idxs, counts));
    }
    inputs
}

fn count_combinations(spring: &str, counts: &[usize]) -> i64 {
    if !spring.contains('?') {
        let sp_counts: Vec<usize> = spring
            .split('.')
            .filter(|x| !x.is_empty())
            .map(|x| x.len())
            .collect();
        if sp_counts == counts {
            return 1;
        } else {
            return 0;
        }
    } else if counts.is_empty() {
        if spring.contains('#') {
            return 0;
        }
        return 1;
    } else if counts.iter().sum::<usize>()
        > (spring.matches('?').count() + spring.matches('#').count())
    {
        return 0;
    } else if spring.matches('#').count() > counts.iter().sum::<usize>() {
        return 0;
    }

    let mut count = 0;
    let idx = spring.find(|c| c == '?' || c == '#').unwrap();
    let spring = &spring[idx..];

    let dot_variant = spring.replacen('?', ".", 1);
    let dot_split = dot_variant.split('.').collect::<Vec<&str>>();
    if dot_split[0].len() == counts[0] {
        count += count_combinations(&dot_split[1..].join("."), &counts[1..]);
    } else if dot_split[0].is_empty() {
        count += count_combinations(&dot_split.join("."), counts);
    }

    let hash_variant = spring.replacen('?', "#", 1);
    count += count_combinations(&hash_variant, counts);

    count
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let inputs = read_file(inp);
    let mut res = 0;
    for (spring, _, counts) in &inputs {
        res += count_combinations(spring, counts);
    }
    res
}

#[pyfunction]
pub fn part2(_inp: &str) -> i64 {
    // part 2 is unfinished in the original program
    0
}

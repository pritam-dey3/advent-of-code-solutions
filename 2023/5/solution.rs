use pyo3::prelude::*;
use std::collections::{HashMap, HashSet};

fn get_seeds_n_maps(inp: &str) -> (Vec<i64>, HashMap<String, Vec<Vec<i64>>>) {
    let mut maps: HashMap<String, Vec<Vec<i64>>> = HashMap::new();
    let lines: Vec<&str> = inp.lines().collect();

    let seeds: Vec<i64> = lines[0][7..]
        .split(' ')
        .map(|s| s.parse::<i64>().unwrap())
        .collect();

    let gaps: Vec<i64> = lines
        .iter()
        .enumerate()
        .filter(|&(_, s)| s.is_empty())
        .map(|(i, _)| i as i64)
        .collect();

    let sections = [
        "seed2soil",
        "soil2fert",
        "fert2water",
        "water2light",
        "light2temp",
        "temp2humid",
    ];
    for (idx, name) in sections.iter().enumerate() {
        let mut mapped: Vec<Vec<i64>> = Vec::new();
        for i in gaps[idx] + 2..gaps[idx + 1] {
            mapped.push(
                lines[i as usize]
                    .split(' ')
                    .map(|s| s.parse::<i64>().unwrap())
                    .collect(),
            );
        }
        maps.insert(name.to_string(), mapped);
    }

    let mut humid2location: Vec<Vec<i64>> = Vec::new();
    for i in gaps[6] + 2..lines.len() as i64 {
        humid2location.push(
            lines[i as usize]
                .split(' ')
                .map(|s| s.parse::<i64>().unwrap())
                .collect(),
        );
    }
    maps.insert("humid2location".to_string(), humid2location);

    (seeds, maps)
}

fn get_map(source: i64, map: &[Vec<i64>]) -> i64 {
    for range in map {
        if range[1] <= source && source < range[1] + range[2] {
            return range[0] + (source - range[1]);
        }
    }
    source
}

fn seed2location(seed: i64, maps: &HashMap<String, Vec<Vec<i64>>>) -> i64 {
    let soil = get_map(seed, maps.get("seed2soil").unwrap());
    let fert = get_map(soil, maps.get("soil2fert").unwrap());
    let water = get_map(fert, maps.get("fert2water").unwrap());
    let light = get_map(water, maps.get("water2light").unwrap());
    let temp = get_map(light, maps.get("light2temp").unwrap());
    let humid = get_map(temp, maps.get("temp2humid").unwrap());
    get_map(humid, maps.get("humid2location").unwrap())
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let (seeds, maps) = get_seeds_n_maps(inp);
    let mut min_loc = i64::MAX;

    for seed in &seeds {
        let loc = seed2location(*seed, &maps);
        if loc < min_loc {
            min_loc = loc;
        }
    }

    min_loc
}

fn create_range_map_from_maps(map: &[Vec<i64>]) -> HashMap<(i64, i64), (i64, i64)> {
    let mut range_map: HashMap<(i64, i64), (i64, i64)> = HashMap::new();
    for range in map {
        range_map.insert(
            (range[1], range[1] + range[2]),
            (range[0], range[0] + range[2]),
        );
    }
    range_map
}

fn merge_two_range_map(
    map1: &HashMap<(i64, i64), (i64, i64)>,
    map2: &HashMap<(i64, i64), (i64, i64)>,
) -> HashMap<(i64, i64), (i64, i64)> {
    let mut breakpoints: Vec<i64> = Vec::new();
    for (_, d) in map1.iter() {
        breakpoints.push(d.0);
        breakpoints.push(d.1);
    }
    for (s, _) in map2.iter() {
        breakpoints.push(s.0);
        breakpoints.push(s.1);
    }

    let unq_breakpoints = breakpoints.drain(..).collect::<HashSet<_>>();

    let mut new_map1: HashMap<(i64, i64), (i64, i64)> = HashMap::new();
    for (s, d) in map1.iter() {
        let mut affecting_breakpoints = unq_breakpoints
            .iter()
            .filter(|&bp| d.0 < *bp && *bp < d.1 - 1)
            .collect::<Vec<_>>();
        affecting_breakpoints.sort();
        affecting_breakpoints.insert(0, &d.0);
        affecting_breakpoints.push(&d.1);

        let mut start = s.0;
        for i in 0..affecting_breakpoints.len() - 1 {
            let y0 = affecting_breakpoints[i];
            let y1 = affecting_breakpoints[i + 1];
            new_map1.insert((start, start + y1 - y0), (*y0, *y1));
            start = start + y1 - y0;
        }
    }

    let mut new_map2: HashMap<(i64, i64), (i64, i64)> = HashMap::new();
    for (s, d) in map2.iter() {
        let mut affecting_breakpoints = unq_breakpoints
            .iter()
            .filter(|&bp| s.0 < *bp && *bp < s.1 - 1)
            .collect::<Vec<_>>();
        affecting_breakpoints.sort();
        affecting_breakpoints.insert(0, &s.0);
        affecting_breakpoints.push(&s.1);

        let mut start = d.0;
        for i in 0..affecting_breakpoints.len() - 1 {
            let y0 = affecting_breakpoints[i];
            let y1 = affecting_breakpoints[i + 1];
            new_map2.insert((*y0, *y1), (start, start + y1 - y0));
            start = start + y1 - y0;
        }
    }

    let mut final_map: HashMap<(i64, i64), (i64, i64)> = HashMap::new();
    for (s, d) in new_map1.iter() {
        if new_map2.contains_key(d) {
            final_map.insert(*s, *new_map2.get(d).unwrap());
            new_map2.remove(d);
        } else {
            final_map.insert(*s, *d);
        }
    }
    for (s, d) in new_map2.iter() {
        final_map.insert(*s, *d);
    }
    final_map
}

fn merge_maps(maps: &HashMap<String, Vec<Vec<i64>>>) -> HashMap<(i64, i64), (i64, i64)> {
    let mut merged = create_range_map_from_maps(maps.get("seed2soil").unwrap());
    for name in [
        "soil2fert",
        "fert2water",
        "water2light",
        "light2temp",
        "temp2humid",
        "humid2location",
    ] {
        let next = create_range_map_from_maps(maps.get(name).unwrap());
        merged = merge_two_range_map(&merged, &next);
    }
    merged
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let (seeds, maps) = get_seeds_n_maps(inp);
    let final_map = merge_maps(&maps);
    let mut inflection_points: HashMap<i64, i64> = HashMap::new();

    for (s, d) in final_map.iter() {
        inflection_points.insert(s.0, d.0);
        inflection_points.insert(s.1 - 1, d.1 - 1);
    }

    let mut intersecting_inflection_points: HashMap<i64, i64> = HashMap::new();

    for i in 0..seeds.len() / 2 - 1 {
        let seeds_span = seeds[2 * i]..seeds[2 * i] + seeds[2 * i + 1];
        for (k, v) in inflection_points.iter() {
            if seeds_span.contains(k) {
                intersecting_inflection_points.insert(*k, *v);
            }
        }
    }

    let mut min_loc: i64 = i64::MAX;

    for (_, v) in intersecting_inflection_points.iter() {
        if *v < min_loc {
            min_loc = *v;
        }
    }

    min_loc
}

use pyo3::prelude::*;
use std::collections::HashMap;

fn get_cards_and_numbers(inp: &str) -> Vec<(i32, Vec<i32>, Vec<i32>)> {
    let mut all_cards: Vec<(i32, Vec<i32>, Vec<i32>)> = Vec::new();
    for line in inp.lines() {
        let card_split: Vec<&str> = line.split(':').collect();
        let card: i32 = card_split[0]
            .split(' ')
            .filter(|s| !s.is_empty())
            .collect::<Vec<&str>>()[1]
            .trim()
            .parse()
            .unwrap();
        let numbers_split: Vec<&str> = card_split[1].split('|').collect();
        let winning_numbers: Vec<i32> = numbers_split[0]
            .split(' ')
            .filter(|s| !s.is_empty())
            .map(|x| x.parse::<i32>().unwrap())
            .collect();
        let sampled_numbers: Vec<i32> = numbers_split[1]
            .split(' ')
            .filter(|s| !s.is_empty())
            .map(|x| x.parse::<i32>().unwrap())
            .collect();
        all_cards.push((card, winning_numbers, sampled_numbers));
    }
    all_cards
}

fn get_match_count(winning_numbers: &[i32], sampled_numbers: &[i32]) -> i32 {
    let mut count: i32 = -1;
    for num in sampled_numbers {
        if winning_numbers.contains(num) {
            count += 1;
        }
    }
    count
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let all_cards = get_cards_and_numbers(inp);
    let mut sum = 0;
    for (_, winning_numbers, sampled_numbers) in &all_cards {
        let count = get_match_count(winning_numbers, sampled_numbers);
        if count >= 0 {
            sum += i32::pow(2, count as u32);
        }
    }
    sum as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let all_cards = get_cards_and_numbers(inp);
    let mut card_counts: HashMap<i32, i32> = HashMap::new();

    for (card, winning_numbers, sampled_numbers) in &all_cards {
        card_counts.insert(*card, card_counts.get(card).unwrap_or(&0) + 1);
        let count = get_match_count(winning_numbers, sampled_numbers);
        for copy_card in card + 1..card + count + 2 {
            let val = card_counts.get(&copy_card).unwrap_or(&0);
            card_counts.insert(copy_card, val + card_counts.get(card).unwrap());
        }
    }
    let mut sum = 0;
    for (_, count) in card_counts {
        sum += count;
    }
    sum as i64
}

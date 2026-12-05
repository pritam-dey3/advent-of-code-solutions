use pyo3::prelude::*;
use regex::Regex;
use std::cmp::Ordering;
use std::collections::HashMap;

fn read_file(inp: &str) -> HashMap<String, i32> {
    let mut hands: HashMap<String, i32> = HashMap::new();

    let re = Regex::new(r"([A-Z0-9]{5})\s(\d+)").unwrap();
    for line in inp.lines() {
        let caps = re.captures(line).unwrap();
        hands.insert(caps[1].to_string(), caps[2].parse::<i32>().unwrap());
    }
    hands
}

#[derive(Debug, PartialEq, Eq, PartialOrd, Ord)]
enum Kind {
    HighCard = 1,
    OnePair = 2,
    TwoPairs = 3,
    ThreeOfAKind = 4,
    FullHouse = 5,
    FourOfAKind = 6,
    FiveOfAKind = 7,
}

fn find_kind(hand: &String) -> Kind {
    let chars = hand.chars().collect::<Vec<char>>();
    let mut counts: HashMap<char, i32> = HashMap::new();

    for c in chars {
        let count = counts.entry(c).or_insert(0);
        *count += 1;
    }

    let n_chars = counts.len();
    let max_count = counts.values().max().unwrap();

    match (n_chars, max_count) {
        (1, 5) => Kind::FiveOfAKind,
        (2, 3) => Kind::FullHouse,
        (2, 4) => Kind::FourOfAKind,
        (3, 3) => Kind::ThreeOfAKind,
        (3, 2) => Kind::TwoPairs,
        (4, 2) => Kind::OnePair,
        (5, 1) => Kind::HighCard,
        _ => panic!("Invalid hand: {}", hand),
    }
}

fn second_ordering(hand1: &String, hand2: &String, pt1: bool) -> Ordering {
    let mut card_value: HashMap<char, i32> = HashMap::new();
    card_value.insert('A', 14);
    card_value.insert('K', 13);
    card_value.insert('Q', 12);
    if pt1 {
        card_value.insert('J', 11);
    } else {
        card_value.insert('J', 1);
    }
    card_value.insert('T', 10);

    for i in 2..10 {
        card_value.insert(i.to_string().chars().next().unwrap(), i);
    }

    let hand1 = hand1.chars().collect::<Vec<char>>();
    let hand2 = hand2.chars().collect::<Vec<char>>();
    for i in 0..5 {
        if hand1[i] == hand2[i] {
            continue;
        } else {
            return card_value
                .get(&hand1[i])
                .unwrap()
                .cmp(card_value.get(&hand2[i]).unwrap());
        }
    }

    Ordering::Equal
}

fn combinations_with_replacement<T: Clone>(
    elements: &[T],
    k: usize,
    current_combination: &mut Vec<T>,
    all_combinations: &mut Vec<Vec<T>>,
    index: usize,
) {
    if k == 0 {
        all_combinations.push(current_combination.clone());
        return;
    }

    for i in index..elements.len() {
        current_combination.push(elements[i].clone());
        combinations_with_replacement(elements, k - 1, current_combination, all_combinations, i);
        current_combination.pop();
    }
}

fn find_strongest(hand: &String) -> String {
    let mut j_locs: Vec<usize> = Vec::new();
    let mut cards: Vec<char> = Vec::new();

    for (i, c) in hand.chars().enumerate() {
        if c == 'J' {
            j_locs.push(i);
        } else {
            cards.push(c);
        }
    }

    let j_count = j_locs.len();
    if j_count == 0 {
        return hand.clone();
    }

    let mut all_combinations: Vec<Vec<char>> = Vec::new();
    let mut current_combination: Vec<char> = Vec::new();
    combinations_with_replacement(
        &cards,
        j_count,
        &mut current_combination,
        &mut all_combinations,
        0,
    );

    let mut best_hand = hand.clone();
    for comb in all_combinations {
        let mut new_hand = hand.clone();
        for i in j_locs.iter() {
            for card in comb.iter() {
                new_hand.replace_range(i..&(i + 1), card.to_string().as_str());
            }
        }
        if find_kind(&new_hand) > find_kind(&best_hand) {
            best_hand = new_hand;
        }
    }

    best_hand
}

fn compare_hands(hand1: &String, hand2: &String) -> Ordering {
    let hand1_kind = find_kind(hand1);
    let hand2_kind = find_kind(hand2);

    if hand1_kind > hand2_kind {
        return Ordering::Greater;
    } else if hand1_kind < hand2_kind {
        return Ordering::Less;
    } else if hand1_kind == hand2_kind {
        return second_ordering(hand1, hand2, true);
    }
    panic!("Invalid hands: {} {}", hand1, hand2);
}

fn compare_hands_p2(hand1: &String, hand2: &String) -> Ordering {
    let best_hand1_kind = find_kind(&find_strongest(hand1));
    let best_hand2_kind = find_kind(&find_strongest(hand2));

    if best_hand1_kind > best_hand2_kind {
        return Ordering::Greater;
    } else if best_hand1_kind < best_hand2_kind {
        return Ordering::Less;
    } else if best_hand1_kind == best_hand2_kind {
        return second_ordering(hand1, hand2, false);
    }
    panic!("Invalid hands: {} {}", hand1, hand2);
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let inputs = read_file(inp);
    let mut cards = inputs.keys().collect::<Vec<&String>>();
    cards.sort_by(|a, b| compare_hands(a, b));

    let mut res = 0;

    for i in 0..cards.len() {
        res += inputs.get(cards[i]).unwrap() * (i as i32 + 1);
    }
    res as i64
}

#[pyfunction]
pub fn part2(inp: &str) -> i64 {
    let inputs = read_file(inp);
    let mut cards = inputs.keys().collect::<Vec<&String>>();
    cards.sort_by(|a, b| compare_hands_p2(a, b));

    let mut res = 0;

    for i in 0..cards.len() {
        res += inputs.get(cards[i]).unwrap() * (i as i32 + 1);
    }
    res as i64
}

use pyo3::prelude::*;
use std::cell::RefCell;
use std::fmt;
use std::rc::{Rc, Weak};

#[derive(Clone)]
enum Element {
    Regular(i32),
    Pair(Rc<RefCell<Pair>>),
}

#[derive(Clone)]
struct Pair {
    depth: i32,
    left: Element,
    right: Element,
    parent: Option<Weak<RefCell<Pair>>>,
}

impl fmt::Display for Pair {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "[{},{}]", self.left, self.right)
    }
}

impl fmt::Display for Element {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Element::Regular(x) => write!(f, "{}", x),
            Element::Pair(x) => write!(f, "{}", x.borrow()),
        }
    }
}

type PairType = Rc<RefCell<Pair>>;
type InputType = Vec<PairType>;

fn load_pair(line: &str) -> (PairType, &str) {
    let mut line = line;
    let pair = Rc::new(RefCell::new(Pair {
        depth: 0,
        left: Element::Regular(-1),
        right: Element::Regular(-1),
        parent: None,
    }));
    assert_eq!(&line[0..1] == "[", true);

    if &line[1..2] == "[" {
        let (left, line_) = load_pair(&line[1..]);
        line = line_;
        (*pair).borrow_mut().left = Element::Pair(Rc::clone(&left));
        (*left).borrow_mut().parent = Some(Rc::downgrade(&pair));
        (*left).borrow_mut().inc_depth();
    } else {
        (*pair).borrow_mut().left = Element::Regular(line[1..2].parse().unwrap());
        line = &line[2..];
    }

    assert_eq!(&line[0..1] == ",", true);

    if &line[1..2] == "[" {
        let (right, line_) = load_pair(&line[1..]);
        line = line_;
        (*pair).borrow_mut().right = Element::Pair(Rc::clone(&right));
        (*right).borrow_mut().parent = Some(Rc::downgrade(&pair));
        (*right).borrow_mut().inc_depth();
    } else {
        (*pair).borrow_mut().right = Element::Regular(line[1..2].parse().unwrap());
        line = &line[2..];
    }

    assert_eq!(&line[0..1] == "]", true);

    line = &line[1..];

    (pair, line)
}

fn read_file(inp: &str) -> InputType {
    let mut pairs: Vec<Rc<RefCell<Pair>>> = Vec::new();

    for line in inp.lines() {
        let (pair, _) = load_pair(line);
        pairs.push(pair);
    }

    pairs
}

#[allow(dead_code)]
impl Pair {
    fn inc_depth(&mut self) {
        self.depth += 1;
        if let Element::Pair(x) = &self.left {
            x.borrow_mut().inc_depth();
        }
        if let Element::Pair(x) = &self.right {
            x.borrow_mut().inc_depth();
        }
    }

    fn show(&self) {
        println!("{}: {}", self.depth, self);
        if let Element::Pair(x) = &self.left {
            x.borrow().show();
        }
        if let Element::Pair(x) = &self.right {
            x.borrow().show();
        }
    }

    fn find_sibling(&self, from_right: bool) {
        if from_right {}
    }

    fn explode_children(&mut self) {
        if let Element::Pair(x) = &self.left {
            if x.borrow().depth < 4 {
                x.borrow_mut().explode_children();
            } else {
                let child_left = x.borrow().left.clone();
                assert!(matches!(child_left, Element::Regular(_)));
                let child_right = x.borrow().right.clone();
                assert!(matches!(child_right, Element::Regular(_)));
            }
        }
    }
}

fn sum_pair(p1: &PairType, p2: &PairType) -> PairType {
    let res: PairType = Rc::new(RefCell::new(Pair {
        depth: 0,
        left: Element::Pair(Rc::clone(p1)),
        right: Element::Pair(Rc::clone(p2)),
        parent: None,
    }));

    if let Element::Pair(x) = &res.borrow().left {
        x.borrow_mut().inc_depth();
    }
    if let Element::Pair(x) = &res.borrow().right {
        x.borrow_mut().inc_depth();
    }

    res
}

#[pyfunction]
pub fn part1(inp: &str) -> i64 {
    let pairs = read_file(inp);
    let _sum = sum_pair(&pairs[0], &pairs[1]);

    // explosion and splitting are unfinished in the original program
    0
}

#[pyfunction]
pub fn part2(_inp: &str) -> i64 {
    // part 2 is unfinished in the original program
    0
}

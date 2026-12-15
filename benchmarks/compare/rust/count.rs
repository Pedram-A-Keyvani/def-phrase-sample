use std::collections::HashMap;
use std::io::stdin;

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let mut counts: HashMap<&str, i64> = HashMap::new();
    for word in data.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }
    println!("{}", counts.len());
    println!("{}", counts["w7"]);
    println!("{}", counts["w500"]);
}

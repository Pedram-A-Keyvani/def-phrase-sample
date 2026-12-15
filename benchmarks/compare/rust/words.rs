use std::io::stdin;

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let found: Vec<&str> = data.split_whitespace().collect();
    let letters: usize = found.iter().map(|word| word.chars().count()).sum();
    println!("{}", found.len());
    println!("{}", letters);
}

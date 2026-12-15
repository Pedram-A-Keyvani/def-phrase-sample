use std::io::stdin;

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let mut found: i64 = 0;
    for word in data.split_whitespace() {
        found += word.chars().nth(1).unwrap() as i64;
        found += word.trim().chars().count() as i64;
    }
    println!("{}", found);
}

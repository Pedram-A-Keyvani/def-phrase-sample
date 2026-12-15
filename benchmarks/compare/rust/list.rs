use std::io::stdin;

fn main() {
    let mut line = String::new();
    stdin().read_line(&mut line).unwrap();
    let size: i64 = line.trim().parse().unwrap();
    let mut items = Vec::new();
    for n in 1..=size {
        items.push(n);
    }
    println!("{}", items.len());
    println!("{}", items.iter().sum::<i64>());
    println!("{}", items.iter().max().unwrap());
}

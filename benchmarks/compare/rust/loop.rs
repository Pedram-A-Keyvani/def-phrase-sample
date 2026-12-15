use std::io::stdin;

fn main() {
    let mut line = String::new();
    stdin().read_line(&mut line).unwrap();
    let size: i64 = line.trim().parse().unwrap();
    let mut total: i64 = 0;
    for n in 1..=size {
        total = if total > n { total - n } else { total + n + 7 };
    }
    println!("{}", total);
}

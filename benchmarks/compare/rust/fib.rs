use std::io::stdin;

fn fibonacci(n: i64) -> i64 {
    if n < 2 { n } else { fibonacci(n - 1) + fibonacci(n - 2) }
}

fn main() {
    let mut line = String::new();
    stdin().read_line(&mut line).unwrap();
    println!("{}", fibonacci(line.trim().parse().unwrap()));
}

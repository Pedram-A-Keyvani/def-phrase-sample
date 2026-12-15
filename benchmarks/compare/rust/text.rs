use std::io::stdin;

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let data = data.trim_end_matches('\n');
    let parts: Vec<&str> = data.split(',').map(|part| part.trim()).collect();
    let swapped = data.replace(",", "; ");
    println!("{}", parts.len());
    println!("{}", swapped.chars().count());
}

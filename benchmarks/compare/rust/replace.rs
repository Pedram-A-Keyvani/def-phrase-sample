use std::io::stdin;

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let data = data.trim_end_matches('\n');
    let swapped = data.replace(",", "; ");
    println!("{}", swapped.chars().count());
}

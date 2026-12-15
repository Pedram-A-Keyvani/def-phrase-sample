use std::collections::HashMap;
use std::fmt::Write;
use std::io::stdin;

// A text as JSON writes it, in quotes: letters outside ASCII as \uXXXX.
fn json_text(out: &mut String, text: &str) {
    out.push('"');
    for c in text.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '\u{8}' => out.push_str("\\b"),
            '\u{c}' => out.push_str("\\f"),
            ' '..='~' => out.push(c),
            _ => {
                let mut units = [0u16; 2];
                for unit in c.encode_utf16(&mut units) {
                    write!(out, "\\u{:04x}", unit).unwrap();
                }
            }
        }
    }
    out.push('"');
}

fn main() {
    let mut data = String::new();
    stdin().read_line(&mut data).unwrap();
    let data = data.trim_end_matches('\n');
    let mut rows: Vec<HashMap<&str, &str>> = Vec::new();
    for word in data.split_whitespace() {
        let mut row = HashMap::new();
        row.insert("word", word);
        rows.push(row);
    }
    let mut out = String::from("[");
    for (i, row) in rows.iter().enumerate() {
        if i > 0 {
            out.push_str(", ");
        }
        out.push('{');
        for (j, (name, value)) in row.iter().enumerate() {
            if j > 0 {
                out.push_str(", ");
            }
            json_text(&mut out, name);
            out.push_str(": ");
            json_text(&mut out, value);
        }
        out.push('}');
    }
    out.push(']');
    println!("{}", out.chars().count());
    let mut whole = String::new();
    json_text(&mut whole, data);
    println!("{}", whole.chars().count());
}

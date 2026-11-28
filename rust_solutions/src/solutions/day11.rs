use std::collections::HashMap;

const YOU: &'static str = "you";
const OUT: &'static str = "out";

pub fn sol(input: &str) -> usize {
    let device_map: HashMap<&str, Vec<&str>> = input
        .lines()
        .map(|line| {
            let (key, values) = line.split_once(":").unwrap();
            let key = key.trim();
            let values: Vec<&str> = values.split_whitespace().collect();
            (key, values)
        })
        .collect();

    let mut stack = Vec::from([YOU]);
    let mut num_paths: usize = 0;
    while stack.len() != 0 {
        let device = stack.pop().unwrap();
        if device == OUT {
            num_paths += 1;
            continue;
        }

        if let Some(next_devices) = device_map.get(device) {
            stack.extend(next_devices.iter().copied());
        }
    }

    num_paths
}

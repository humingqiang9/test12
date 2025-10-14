fn main() {
    // --- Ownership Demo ---

    // 1. Creating a String (allocated on the heap)
    let s1 = String::from("hello");
    println!("Initial value of s1: {}", s1);

    // 2. Moving s1 to s2 (s1 is no longer valid after this)
    // The heap data is moved, not copied. Ownership is transferred.
    let s2 = s1;
    println!("Value of s2 after move: {}", s2);
    // println!("Value of s1 after move: {}", s1); // This line would cause a compile-time error!

    // 3. Demonstrating a function taking ownership
    let s3 = String::from("world");
    println!("Value of s3 before function call: {}", s3);
    takes_ownership(s3); // s3's value is moved into the function
    // println!("Value of s3 after function call: {}", s3); // This line would also cause a compile-time error!

    // 4. Demonstrating a function returning ownership
    let s4 = gives_ownership(); // Function returns ownership to s4
    println!("Value of s4 after receiving ownership: {}", s4);

    let s5 = String::from("take and return");
    println!("Value of s5 before function: {}", s5);
    let s6 = takes_and_gives_back(s5); // s5 is moved in, s6 receives the returned ownership
    println!("Value of s6 after function: {}", s6);
    // println!("Value of s5 after function: {}", s5); // Error: s5 is no longer valid
}

// This function takes ownership of the String passed to it
fn takes_ownership(some_string: String) {
    println!("Inside takes_ownership, got value: {}", some_string);
} // The value is dropped here, out of scope

// This function creates a String and gives back ownership
fn gives_ownership() -> String {
    let some_string = String::from("yours");
    some_string // Return the String, transferring ownership
}

// This function takes ownership and then returns it
fn takes_and_gives_back(a_string: String) -> String {
    a_string // Return the input value, transferring ownership back
}
// Basic Function

function greet() {
    console.log("Hello Students");
}

greet();

// Function with Parameters and Return

function add(a, b) {
    return a + b;
}

console.log(add(10, 20));

// Function Expression

const multiply = function(a, b) {
    return a * b;
};

console.log(multiply(10, 20));

// Arrow Function

const subtract = (a, b) => {
    return a - b;
};

console.log(subtract(20, 10));

// Arrow Function (Short Syntax)

const square = num => num * num;

console.log(square(5));

// simple interest in different function format

// 1. Normal Function

function simpleInterest(p, r, t) {
    return (p * r * t) / 100;
}

console.log(simpleInterest(10000, 5, 2));


// 2. Arrow Function

const simpleInterestArrow = (p, r, t) => {
    return (p * r * t) / 100;
};

console.log(simpleInterestArrow(10000, 5, 2));


// 3. Arrow Function – Short Syntax

const simpleInterestShort = (p, r, t) => (p * r * t) / 100;

console.log(simpleInterestShort(10000, 5, 2));
// Creating an Array

let fruits = ["Apple", "Mango", "Orange"];

console.log(fruits);

// Accessing Array Elements

console.log(fruits[0]);
console.log(fruits[1]);

// Adding Elements

fruits.push("Banana");       // Add at the end
fruits.unshift("Grapes");    // Add at the beginning

console.log(fruits);

// Removing Elements

fruits.pop();                // Remove from the end
fruits.shift();              // Remove from the beginning

console.log(fruits);

// Finding Array Length

console.log(fruits.length);

// Updating an Element

fruits[1] = "Pineapple";

console.log(fruits);

// Finding an Element

console.log(fruits.includes("Mango"));

// Finding the Index

console.log(fruits.indexOf("Orange"));

// Looping Through an Array

for (let fruit of fruits) {
    console.log(fruit);
}

// map() - Transform Elements

let numbers = [1, 2, 3, 4, 5];

let doubled = numbers.map(num => num * 2);

console.log(doubled);

// filter() - Filter Elements

let filtered = numbers.filter(num => num > 3);

console.log(filtered);

// reduce() - Combine Elements

let sum = numbers.reduce((total, num) => total + num, 0);

console.log(sum);
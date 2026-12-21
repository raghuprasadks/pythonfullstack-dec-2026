// for loop

for (let i = 1; i <= 5; i++) {
    console.log(i);
}

// while loop

let j = 1;

while (j <= 5) {
    console.log(j);
    j++;
}

// do-while loop

let k = 10;

while (k <= 5) {
    console.log(k);
    k++;
}


let l = 10;

do {
    console.log(l);
    l++;
} while (l <= 5);

// break statement

for (let k = 1; k <= 5; k++) {
    if (k == 3) {
        break;
    }
    console.log(k);
}

// continue statement

for (let n = 1; n <= 5; n++) {
    if (n == 3) {
        continue;
    }
    console.log(n);
}


// for...of loop

let fruits = ["Apple", "Banana", "Mango"];

for (let fruit of fruits) {
    console.log(fruit);
}


// for...in loop

let student = {
    name: "Rahul",
    age: 20,
    course: "BCA"
};

for (let key in student) {
    console.log(key, student[key]);
}

// - for...in → Used to iterate over object keys.
// - for...of → Used to iterate over array values.
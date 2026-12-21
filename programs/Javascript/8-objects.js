// Creating an Object

let student = {
    name: "Rahul",
    age: 20,
    course: "BCA"
};

// Accessing Object Properties

console.log(student.name);
console.log(student.age);

// Updating a Property

student.age = 21;

console.log(student.age);

// Accessing using Bracket Notation

console.log(student["name"]);

// Adding a New Property

student.city = "Bangalore";

console.log(student);

// Deleting a Property

delete student.course;

console.log(student);

// Checking if a Property Exists

console.log("name" in student);

// Getting All Property Names

console.log(Object.keys(student));

// Getting All Property Values

console.log(Object.values(student));

// Getting Properties and Values

console.log(Object.entries(student));

// Looping Through an Object

for (let key in student) {
    console.log(key, student[key]);
}
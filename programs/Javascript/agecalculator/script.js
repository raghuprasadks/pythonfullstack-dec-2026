
function calculateAge() {
    let birthYear = Number(document.getElementById("birthYear").value);
    let currentYear = new Date().getFullYear();

    if (birthYear == 0 || birthYear < 1900 ||
        birthYear > currentYear) {
        document.getElementById("result").innerHTML =
            "Please enter a valid birth year";
    } else {
        let age = currentYear - birthYear;

        document.getElementById("result").innerHTML =
            "Your age is approximately " + age + " years";
    }
}

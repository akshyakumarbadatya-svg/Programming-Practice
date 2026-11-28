// ! 1. Print Numbers 1 to 10 using for loop

// for (let i=1; i <= 10; i++)
// {
//     console.log(i)
// }
// ! 2. Print Numbers 1 to 10 using while loop
// let i = 10; 
// while (i >= 1) {
//     console.log(i);
//     i--;
// }
// ! 3.
// count=0
const username = "Akshya Kumar";
const password = "Akshya@2929";
let count = 0;

const input = require("prompt-sync")({ sigint: true });

while (count < 3) {
    const Username = input("Enter your username: ".toUpperCase());
    const Password = input("Enter your password: ");
if (username===Username && password===Password){
    console.log("Authentication Granted !")
        break;}
else{
    count +=1
    if (count===3){
        console.log("You exceed the Maximum limits")
    }
    else {
        console.log(`Authentication Failed,You have ${3-count} Attempt Left `)
    }
}
}
    
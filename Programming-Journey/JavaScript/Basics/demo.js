// let a = 10;
// let b = 20;
// console.log("variable a:",a,"variable b", b)
// console.log("Addition of variable :",a+b)

// * -----var are global scope variable---------
// var Name='Raaz'
// console.log(Name)

// declaration
var a;
console.log("before Declaration", a);
// ----re-declaraiton
var a = 10;
console.log("After declare a value of a is", a);

// re-initailiization
var b = 20;
console.log("Value Of b before the re-init", b);
b = 25;
console.log("Value of b After re-init", b);

//if i'm initialization a variable using var inside the function can i access the same variable inside the function ?
var course = "Java Full Stack";
{
  console.log("inside the blocke u accessed Value: ", course);
}

// if i am init a var using var outside the fun can i access the same variable inside the
var course = "Java Full Stack";
{
  // console.log('inside the blocke u accessed Value: ',course)
}
console.log("outside the block accessed value of course :", course);

//using function access the value or not

var place = "Bhubaneswar";
function print() {
  console.log("Value of place inside the function :", place);
}
function print() {
  var place = "Bhubaneswar";
}
console.log("Value of place inside the function :", place);

let state;
{
  let state = "Karantaka";
  console.log("using let function in a block of it accessed :", state);
}
let roolno;
let rollno = 34;
console.log(
  "Let keyword in JS allows us to reassign value after creted a variable ",
  rollno,
);

const city = 12;
console.log("It u dont declare a value it can create ");

let village = "Talapada";
console.log("Before initializaton : ", village);
village = "Ichhapuram";
console.log("Afte reinitailization : ", village);

let pincode = "761209";
console.log("Before declaration :", pincode);

// let pincode=

let place = "Banglore";

{
  console.log("Inside the function", place);
}

// we can not access outside the block
// {
//     let rlno=45

// }
// console.log("outhside the function ",rlono)

let place = "Mumbai";
function display() {
  console.log("value of place inside the funcrtion :", place);
}

// function display
